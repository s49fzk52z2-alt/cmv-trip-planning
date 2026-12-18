#!/usr/bin/env python3
"""
audit_pins.py — Reusable CMV Trip Planning Pin & Path Audit Script (stdlib only).

Checks a route's pins before delivery:
  1. Parses a GPX file (<wpt> or <rtept>), a Hammer URL (or .txt containing one),
     or a JSON/CSV pin list.
  2. Runs a leg-by-leg OSRM driving route check (steps=true, overview=full) to detect:
     - U-turns (modifier == 'uturn', type == 'uturn', or sharp >=160 deg reversals)
     - Off-route/side-street loops or excessive detour ratios per leg
     - Pin-to-road snap distance (>15 m = FAIL by default)
  3. Queries Overpass API (single batched query with graceful fallback) to flag any pin
     within 30 m of a competing road / opposite carriageway / ramp (WATCH).
     Fallback (Overpass unavailable/throttled): OSRM /nearest. Pieces of the pin's own
     road (same OSRM road component, duplicate snap of the same pavement, or same
     name/ref lying along the same carriageway) are filtered out, so only genuine
     competing roads, opposite carriageways, ramps, cross streets or drives WATCH.
  4. Prints each leg's ordered highway route numbers (ref chain from the OSRM steps,
     deduplicated sequentially, e.g. "I 39 -> I 80") so permit-corridor drift is visible.
  5. Prints a clean PASS / WATCH / FAIL table and exits non-zero (1) on any FAIL.
"""

import argparse
import csv
import json
import math
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

OSRM_URL = "https://router.project-osrm.org/route/v1/driving"
OVERPASS_URLS = [
    "https://overpass-api.de/api/interpreter",
    "https://overpass.kumi.systems/api/interpreter",
]
USER_AGENT = "CMVTripPlanningAudit/1.0 (stdlib Python)"

NON_DRIVABLE_HIGHWAYS = {
    "footway", "cycleway", "path", "steps", "pedestrian", "track",
    "proposed", "construction", "bridleway", "corridor", "elevator",
    "platform", "raceway", "bus_guideway", "escape", "via_ferrata",
}


def haversine_m(lat1, lon1, lat2, lon2):
    r = 6371000.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 2 * r * math.asin(min(1.0, math.sqrt(a)))


def bearing_deg(lat1, lon1, lat2, lon2):
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dl = math.radians(lon2 - lon1)
    y = math.sin(dl) * math.cos(p2)
    x = math.cos(p1) * math.sin(p2) - math.sin(p1) * math.cos(p2) * math.cos(dl)
    return (math.degrees(math.atan2(y, x)) + 360.0) % 360.0


def angle_diff_deg(b1, b2):
    d = abs(b1 - b2) % 360.0
    return 360.0 - d if d > 180.0 else d


def point_to_segment_m(lat, lon, a_lat, a_lon, b_lat, b_lon):
    """Equirectangular local projection distance from point to segment in meters."""
    cos_lat = math.cos(math.radians(lat))
    m_per_deg_lat = 111132.92
    m_per_deg_lon = 111412.84 * cos_lat

    ax, ay = (a_lon - lon) * m_per_deg_lon, (a_lat - lat) * m_per_deg_lat
    bx, by = (b_lon - lon) * m_per_deg_lon, (b_lat - lat) * m_per_deg_lat

    dx, dy = bx - ax, by - ay
    seg_len_sq = dx * dx + dy * dy
    if seg_len_sq == 0.0:
        return math.hypot(ax, ay)
    t = max(0.0, min(1.0, -(ax * dx + ay * dy) / seg_len_sq))
    px, py = ax + t * dx, ay + t * dy
    return math.hypot(px, py)


def point_to_polyline_m(lat, lon, geom):
    if not geom:
        return float("inf")
    if len(geom) == 1:
        return haversine_m(lat, lon, geom[0]["lat"], geom[0]["lon"])
    best = float("inf")
    for i in range(len(geom) - 1):
        d = point_to_segment_m(
            lat, lon,
            geom[i]["lat"], geom[i]["lon"],
            geom[i + 1]["lat"], geom[i + 1]["lon"],
        )
        if d < best:
            best = d
    return best


def parse_hammer_url(text):
    m = re.search(r"https?://hammerapp\.com/app/route/([^\s\"'<>]+)", text)
    if not m:
        raise ValueError("No valid Hammer route URL found.")
    parts = [p for p in m.group(1).strip("/").split("/") if p]
    pins = []
    for idx, part in enumerate(parts, 1):
        coords = part.split(",")
        if len(coords) != 2:
            raise ValueError(f"Invalid coordinate token in Hammer URL: {part}")
        lat, lon = float(coords[0]), float(coords[1])
        pins.append({"name": f"P{idx:02d}", "lat": lat, "lon": lon})
    return pins


def parse_gpx(path):
    tree = ET.parse(path)
    root = tree.getroot()
    ns = ""
    if root.tag.startswith("{"):
        ns = root.tag.split("}")[0] + "}"

    pts = root.findall(f".//{ns}rtept")
    if not pts:
        pts = root.findall(f".//{ns}wpt")
    if not pts:
        raise ValueError(f"No <rtept> or <wpt> elements found in {path}")

    pins = []
    for idx, el in enumerate(pts, 1):
        lat = float(el.attrib["lat"])
        lon = float(el.attrib["lon"])
        name_el = el.find(f"{ns}name")
        name = name_el.text.strip() if (name_el is not None and name_el.text) else f"P{idx:02d}"
        pins.append({"name": name, "lat": lat, "lon": lon})
    return pins


def parse_json(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if isinstance(data, dict) and "pins" in data:
        data = data["pins"]
    if not isinstance(data, list):
        raise ValueError("JSON must be a list of pins or an object with a 'pins' list.")
    pins = []
    for idx, item in enumerate(data, 1):
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            pins.append({"name": f"P{idx:02d}", "lat": float(item[0]), "lon": float(item[1])})
        elif isinstance(item, dict):
            lat = float(item["lat"])
            lon = float(item["lon"])
            name = str(item.get("name") or item.get("label") or item.get("id") or f"P{idx:02d}")
            pins.append({"name": name, "lat": lat, "lon": lon})
        else:
            raise ValueError(f"Unrecognized JSON pin format at index {idx - 1}")
    return pins


def parse_csv(path):
    pins = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, 1):
            lower = {k.strip().lower(): (v.strip() if v else "") for k, v in row.items() if k}
            lat = float(lower.get("lat") or lower.get("latitude"))
            lon = float(lower.get("lon") or lower.get("lng") or lower.get("longitude"))
            name = lower.get("name") or lower.get("label") or lower.get("id") or f"P{idx:02d}"
            pins.append({"name": name, "lat": lat, "lon": lon})
    if not pins:
        raise ValueError(f"No pins parsed from CSV {path}")
    return pins


def load_pins(source):
    if source.startswith("http://") or source.startswith("https://"):
        return parse_hammer_url(source), "hammer_url"
    p = Path(source)
    if not p.exists():
        raise FileNotFoundError(f"Input not found: {source}")
    ext = p.suffix.lower()
    if ext == ".gpx":
        return parse_gpx(p), "gpx"
    if ext == ".json":
        return parse_json(p), "json"
    if ext == ".csv":
        return parse_csv(p), "csv"
    text = p.read_text(encoding="utf-8")
    if "hammerapp.com/app/route/" in text:
        return parse_hammer_url(text), "hammer_txt"
    raise ValueError(f"Unsupported input format: {source}")


def http_json(url, data=None, timeout=8):
    req = urllib.request.Request(
        url,
        data=data,
        headers={"User-Agent": USER_AGENT},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_osrm(pins):
    coords = ";".join(f"{p['lon']:.6f},{p['lat']:.6f}" for p in pins)
    url = f"{OSRM_URL}/{coords}?steps=true&overview=full&geometries=geojson"
    res = http_json(url, timeout=45)
    if res.get("code") != "Ok" or not res.get("routes"):
        raise RuntimeError(f"OSRM error: {res.get('code')} {res.get('message', '')}")
    return res


def analyze_osrm(pins, osrm_res):
    route = osrm_res["routes"][0]
    waypoints = osrm_res.get("waypoints", [])
    legs = route.get("legs", [])

    snap_info = []
    for idx, p in enumerate(pins):
        if idx < len(waypoints):
            wp = waypoints[idx]
            slon, slat = wp["location"]
            dist = haversine_m(p["lat"], p["lon"], slat, slon)
            snap_info.append({
                "snap_m": dist,
                "osrm_dist_m": wp.get("distance", dist),
                "road": wp.get("name") or "(unnamed)",
            })
        else:
            snap_info.append({"snap_m": 0.0, "osrm_dist_m": 0.0, "road": ""})

    leg_issues = [[] for _ in pins]
    leg_summaries = []

    for i, leg in enumerate(legs):
        p_a, p_b = pins[i], pins[i + 1]
        leg_dist = leg.get("distance", 0.0)
        straight = haversine_m(p_a["lat"], p_a["lon"], p_b["lat"], p_b["lon"])
        ratio = (leg_dist / straight) if straight > 50.0 else (leg_dist / 50.0)

        uturns = []
        steps = leg.get("steps", [])
        for s_idx, step in enumerate(steps):
            man = step.get("maneuver", {})
            mtype = man.get("type", "")
            mod = man.get("modifier", "")
            b_bef = man.get("bearing_before")
            b_aft = man.get("bearing_after")
            step_name = step.get("name") or "(unnamed)"

            if mod == "uturn" or mtype == "uturn":
                uturns.append(f"U-turn at {step_name}")
            elif (
                b_bef is not None
                and b_aft is not None
                and mtype not in ("depart", "arrive")
                and step.get("distance", 0) > 15
            ):
                diff = angle_diff_deg(b_bef, b_aft)
                if diff >= 160.0:
                    uturns.append(f"{diff:.0f}deg reversal at {step_name}")

        # Geometry backtrack check across steps (catches immediate reversal after waypoint)
        coords = []
        for step in steps:
            g = step.get("geometry", {}).get("coordinates", [])
            for c in g:
                if not coords or coords[-1] != c:
                    coords.append(c)

        sharp_loop = False
        if straight < 500.0 and leg_dist > max(1500.0, 4.0 * max(straight, 100.0)):
            sharp_loop = True
        elif straight >= 500.0 and straight < 5000.0 and ratio > 2.2:
            sharp_loop = True

        long_detour = (straight >= 5000.0 and ratio > 1.55)

        issues = []
        if uturns:
            issues.append(("FAIL", "; ".join(uturns[:2])))
        if sharp_loop:
            issues.append(("FAIL", f"loop/detour ({leg_dist/1609.344:.2f}mi vs {straight/1609.344:.2f}mi direct)"))
        elif long_detour:
            issues.append(("WATCH", f"high detour ratio {ratio:.2f}x"))

        for sev, msg in issues:
            leg_issues[i].append((sev, f"out->{i+2}: {msg}"))
            leg_issues[i + 1].append((sev, f"in<-{i+1}: {msg}"))

        leg_summaries.append({
            "from": i + 1,
            "to": i + 2,
            "from_name": p_a["name"],
            "to_name": p_b["name"],
            "dist_mi": leg_dist / 1609.344,
            "straight_mi": straight / 1609.344,
            "ratio": ratio,
            "issues": issues,
            "refs": leg_ref_chain(steps),
        })

    return {
        "total_mi": route.get("distance", 0.0) / 1609.344,
        "snap_info": snap_info,
        "leg_issues": leg_issues,
        "leg_summaries": leg_summaries,
    }



def _norm_ref(ref):
    parts = [x.strip() for x in (ref or "").split(";") if x.strip()]
    return "/".join(parts)


def leg_ref_chain(steps):
    """Ordered highway refs along a leg, sequentially deduplicated.

    Uses each step's ref; falls back to the road name when a step has no ref,
    and to "(unnamed)" when neither exists.
    """
    chain = []
    for st in steps:
        label = _norm_ref(st.get("ref")) or (st.get("name") or "").strip() or "(unnamed)"
        if chain and chain[-1] == label:
            continue
        chain.append(label)
    # "(unnamed)" is almost always a ramp/connector with no ref; drop it when the
    # leg has named/ref roads, so the chain reads as the highway route numbers.
    named = [c for c in chain if c != "(unnamed)"]
    if named:
        chain = []
        for c in named:
            if not chain or chain[-1] != c:
                chain.append(c)
    return chain or ["(unnamed)"]


def _hint_components(wp):
    """OSRM /nearest hint: first 8 bytes are forward/reverse road component ids
    (0x7fffffff = none). Same component id = same directed road/carriageway."""
    import base64
    import struct
    h = wp.get("hint") or ""
    try:
        b = base64.urlsafe_b64decode(h + "=" * (-len(h) % 4))
        c = struct.unpack("<2I", b[0:8])
    except Exception:
        return set()
    return set(x for x in c if x != 0x7FFFFFFF)


def _xy(lat0, lon0, lat, lon):
    return ((lon - lon0) * 111412.84 * math.cos(math.radians(lat0)), (lat - lat0) * 111132.92)


def pin_travel_bearings(pins, osrm_res):
    """Travel bearing of the routed path at each pin (from the leg geometry)."""
    legs = osrm_res["routes"][0].get("legs", [])
    out = []
    for i, p in enumerate(pins):
        pts = []
        for li in (i - 1, i):
            if 0 <= li < len(legs):
                for st in legs[li].get("steps", []):
                    for c in st.get("geometry", {}).get("coordinates", []):
                        if not pts or pts[-1] != c:
                            pts.append(c)
        if len(pts) < 2:
            out.append(None)
            continue
        best = min(range(len(pts)), key=lambda k: haversine_m(p["lat"], p["lon"], pts[k][1], pts[k][0]))
        a = pts[max(0, best - 1)]
        b = pts[min(len(pts) - 1, best + 1)]
        out.append(None if a == b else bearing_deg(a[1], a[0], b[1], b[0]))
    return out


def query_osrm_nearest_clearance(pins, bearings=None, number=10):
    """Fallback competing-road check using OSRM /nearest when Overpass is unavailable.

    OSRM returns the nearest routable segments, including several pieces of the
    pin's own road (the next node along, reverse duplicates, ramp continuations).
    Those own-road pieces are filtered out:
      - same OSRM road component id as the pin's road (same directed carriageway),
      - snap within 1.0 m of the pin's own snap (duplicate mapping of the same pavement),
      - same non-empty name as the pin's road, lying along the same carriageway
        (lateral offset from the pin's road line <= 4 m).
    What remains is a competing road, opposite carriageway, parallel ramp, cross
    street or driveway.
    """
    clearance = []
    for i, p in enumerate(pins):
        url = f"https://router.project-osrm.org/nearest/v1/driving/{p['lon']:.6f},{p['lat']:.6f}?number={number}"
        try:
            res = http_json(url, timeout=15)
            wps = res.get("waypoints", [])
        except Exception:
            clearance.append({"nearest_m": None, "competing_m": None, "competing_label": "n/a"})
            continue
        if not wps:
            clearance.append({"nearest_m": None, "competing_m": None, "competing_label": "none"})
            continue

        primary = wps[0]
        p_name = (primary.get("name") or "").strip().lower()
        p_loc = primary.get("location", [p["lon"], p["lat"]])
        tb = bearings[i] if bearings else None

        own_comp = set(_hint_components(primary))
        for wp in wps[1:]:
            if haversine_m(p_loc[1], p_loc[0], wp["location"][1], wp["location"][0]) <= 1.0:
                own_comp |= _hint_components(wp)

        def lateral_m(wp):
            if tb is None:
                return None
            x, y = _xy(p_loc[1], p_loc[0], wp["location"][1], wp["location"][0])
            return abs(x * math.cos(math.radians(tb)) - y * math.sin(math.radians(tb)))

        competing_m = None
        competing_label = "clear (>30m)"
        for wp in wps[1:]:
            w_comp = _hint_components(wp)
            w_name = (wp.get("name") or "").strip().lower()
            d = float(wp.get("distance", 9999.0))
            snap_gap = haversine_m(p_loc[1], p_loc[0], wp["location"][1], wp["location"][0])
            lat_off = lateral_m(wp)
            if w_comp and (w_comp & own_comp):
                continue
            if snap_gap <= 1.0:
                continue
            if w_name and w_name == p_name and lat_off is not None and lat_off <= 4.0:
                continue
            label = wp.get("name") or "(unnamed road/ramp)"
            if w_name and p_name and w_name == p_name:
                label = f"opp/parallel ({label})"
            elif lat_off is not None and lat_off >= 3.0 and abs(lat_off - d) <= 3.0:
                label = f"side/parallel ({label})"
            competing_m = d
            competing_label = label
            break

        clearance.append({
            "nearest_m": float(primary.get("distance", 0.0)),
            "competing_m": competing_m,
            "competing_label": competing_label,
        })
    return clearance


def query_overpass_clearance(pins, radius_m=35, bearings=None):
    """Single batched Overpass query for all pins; graceful fallback on failure."""
    parts = [f"way(around:{radius_m},{p['lat']:.6f},{p['lon']:.6f})[highway];" for p in pins]
    ql = "[out:json][timeout:10];(" + "".join(parts) + ");out body geom;"
    data = urllib.parse.urlencode({"data": ql}).encode("utf-8")

    elements = None
    last_err = None
    for url in OVERPASS_URLS:
        try:
            res = http_json(url, data=data, timeout=30)
            elements = res.get("elements", [])
            break
        except Exception as e:
            last_err = str(e)

    if elements is None:
        return query_osrm_nearest_clearance(pins, bearings), f"Overpass unavailable ({last_err}); used OSRM /nearest fallback for 30m clearance (own-road pieces filtered)"

    ways = []
    for el in elements:
        if el.get("type") != "way":
            continue
        tags = el.get("tags", {})
        hw = tags.get("highway", "")
        if not hw or hw in NON_DRIVABLE_HIGHWAYS:
            continue
        geom = el.get("geometry", [])
        if not geom:
            continue
        ways.append({
            "id": el["id"],
            "highway": hw,
            "name": tags.get("name", ""),
            "ref": tags.get("ref", ""),
            "oneway": tags.get("oneway", ""),
            "nodes": set(el.get("nodes", [])),
            "geom": geom,
        })

    clearance = []
    for p in pins:
        lat, lon = p["lat"], p["lon"]
        scored = []
        for w in ways:
            # Quick bbox reject (~0.001 deg ~ 110 m)
            g0 = w["geom"][0]
            if abs(g0["lat"] - lat) > 0.05 or abs(g0["lon"] - lon) > 0.05:
                continue
            d = point_to_polyline_m(lat, lon, w["geom"])
            if d <= radius_m:
                scored.append((d, w))
        scored.sort(key=lambda x: x[0])

        if not scored:
            clearance.append({"nearest_m": None, "competing_m": None, "competing_label": "none"})
            continue

        primary_d, primary_w = scored[0]
        p_key = (primary_w["ref"] or primary_w["name"] or primary_w["highway"]).lower()

        competing_m = None
        competing_label = "clear (>30m)"
        for d, w in scored[1:]:
            w_key = (w["ref"] or w["name"] or w["highway"]).lower()
            shares_node = bool(primary_w["nodes"] & w["nodes"])
            # Same continuous road segment (shares node + same name/ref + same highway class)
            if shares_node and w_key == p_key and w["highway"] == primary_w["highway"]:
                continue
            # Also skip if it's the exact same way ID
            if w["id"] == primary_w["id"]:
                continue
            # Otherwise it's a distinct road, opposite carriageway, ramp, or intersecting street
            label = w["ref"] or w["name"] or w["highway"]
            if w_key == p_key and not shares_node:
                label = f"opp carriageway ({label})"
            elif w["highway"].endswith("_link"):
                label = f"ramp ({label})"
            competing_m = d
            competing_label = label
            break

        clearance.append({
            "nearest_m": primary_d,
            "competing_m": competing_m,
            "competing_label": competing_label,
        })

    return clearance, None


def main():
    parser = argparse.ArgumentParser(description="CMV Trip Planning Pin & Path Audit (OSRM + Overpass)")
    parser.add_argument("input", help="GPX file, Hammer URL (or .txt with URL), JSON, or CSV pin list")
    parser.add_argument("--no-overpass", action="store_true", help="Skip Overpass competing-road clearance check")
    parser.add_argument("--snap-fail-m", type=float, default=15.0, help="Snap distance fail threshold in meters (default 15)")
    parser.add_argument("--clearance-watch-m", type=float, default=30.0, help="Competing road watch threshold in meters (default 30)")
    parser.add_argument("--json", action="store_true", help="Print JSON output instead of table")
    args = parser.parse_args()

    pins, fmt = load_pins(args.input)
    if len(pins) < 2:
        print("ERROR: Need at least 2 pins to audit a route.", file=sys.stderr)
        sys.exit(2)

    osrm_res = run_osrm(pins)
    osrm_audit = analyze_osrm(pins, osrm_res)

    overpass_note = None
    if args.no_overpass:
        clearance = None
        overpass_note = "Overpass skipped (--no-overpass)"
    else:
        bearings = pin_travel_bearings(pins, osrm_res)
        clearance, overpass_note = query_overpass_clearance(
            pins, radius_m=max(35, int(args.clearance_watch_m + 5)), bearings=bearings)

    rows = []
    counts = {"PASS": 0, "WATCH": 0, "FAIL": 0}

    for idx, p in enumerate(pins):
        snap = osrm_audit["snap_info"][idx]
        l_issues = osrm_audit["leg_issues"][idx]
        clr = clearance[idx] if clearance else None

        status = "PASS"
        reasons = []

        if snap["snap_m"] > args.snap_fail_m:
            status = "FAIL"
            reasons.append(f"snap {snap['snap_m']:.1f}m > {args.snap_fail_m:.0f}m")
        elif snap["snap_m"] > 8.0:
            if status != "FAIL":
                status = "WATCH"
            reasons.append(f"snap {snap['snap_m']:.1f}m")

        for sev, msg in l_issues:
            if sev == "FAIL":
                status = "FAIL"
            elif sev == "WATCH" and status == "PASS":
                status = "WATCH"
            reasons.append(msg)

        comp_str = "n/a"
        if clr is not None:
            if clr["competing_m"] is not None:
                comp_str = f"{clr['competing_m']:.1f}m ({clr['competing_label']})"
                if clr["competing_m"] <= args.clearance_watch_m:
                    if status == "PASS":
                        status = "WATCH"
                    reasons.append(f"competing road {clr['competing_m']:.1f}m")
            else:
                comp_str = ">35m"

        counts[status] += 1
        rows.append({
            "idx": idx + 1,
            "name": p["name"],
            "lat": p["lat"],
            "lon": p["lon"],
            "snap_m": round(snap["snap_m"], 1),
            "road": snap["road"],
            "competing": comp_str,
            "status": status,
            "notes": "; ".join(reasons) if reasons else "OK",
        })

    if args.json:
        print(json.dumps({
            "format": fmt,
            "pin_count": len(pins),
            "osrm_total_mi": round(osrm_audit["total_mi"], 2),
            "counts": counts,
            "overpass_note": overpass_note,
            "rows": rows,
            "legs": [{
                "from": lg["from"], "to": lg["to"],
                "dist_mi": round(lg["dist_mi"], 2),
                "refs": lg["refs"],
                "issues": lg["issues"],
            } for lg in osrm_audit["leg_summaries"]],
        }, indent=2))
    else:
        print(f"CMV Pin Audit | Input: {args.input} ({fmt}) | Pins: {len(pins)} | OSRM Total: {osrm_audit['total_mi']:.2f} mi")
        if overpass_note:
            print(f"Note: {overpass_note}")
        print("-" * 118)
        print(f"{'#':>2}  {'Name':<14} {'Coordinates':<21} {'Snap':>6}  {'Competing Road':<26} {'Status':<6}  {'Notes'}")
        print("-" * 118)
        for r in rows:
            coords_s = f"{r['lat']:.5f},{r['lon']:.5f}"
            print(f"{r['idx']:>2}  {r['name'][:14]:<14} {coords_s:<21} {r['snap_m']:>5.1f}m  {r['competing'][:26]:<26} {r['status']:<6}  {r['notes']}")
        print("-" * 118)
        print(f"SUMMARY: PASS={counts['PASS']}  WATCH={counts['WATCH']}  FAIL={counts['FAIL']}")
        print()
        print("LEG HIGHWAY REFS (OSRM step ref chain; check each leg stays on the permitted roads)")
        print("-" * 118)
        for lg in osrm_audit["leg_summaries"]:
            flags = "; ".join(f"{sev}: {msg}" for sev, msg in lg["issues"]) or "OK"
            print(f"{lg['from']:>2}->{lg['to']:<2} {lg['dist_mi']:8.2f} mi  {' -> '.join(lg['refs'])}")
            if flags != "OK":
                print(f"          leg check: {flags}")
        print("-" * 118)

    sys.stdout.flush()
    sys.exit(1 if counts["FAIL"] > 0 else 0)


if __name__ == "__main__":
    main()
