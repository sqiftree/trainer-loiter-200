#!/usr/bin/env python3
"""Validator statis berkas misi QGC WPL 110 dan parameter ArduPlane."""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import TypedDict


class ValidationReport(TypedDict):
    valid: bool
    waypoint_count: int
    loiter_distances_m: list[float]
    physics: dict[str, float]
    errors: list[str]
    warnings: list[str]

EARTH_RADIUS_M = 6_371_000.0
GRAVITY_MPS2 = 9.80665

CMD_WAYPOINT = 16
CMD_LOITER_UNLIM = 17
CMD_LOITER_TURNS = 18
CMD_LOITER_TIME = 19
CMD_RETURN_TO_LAUNCH = 20
CMD_TAKEOFF = 22
CMD_LOITER_TO_ALT = 31

LOITER_COMMANDS = {
    CMD_LOITER_UNLIM,
    CMD_LOITER_TURNS,
    CMD_LOITER_TIME,
    CMD_LOITER_TO_ALT,
}


@dataclass(frozen=True)
class Waypoint:
    index: int
    current: int
    frame: int
    command: int
    param1: float
    param2: float
    param3: float
    param4: float
    lat: float
    lon: float
    alt: float
    autocontinue: int


def haversine_m(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Hitung jarak permukaan bumi dalam meter antara dua koordinat derajat."""
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lon2 - lon1)
    a = (
        math.sin(dphi / 2.0) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2.0) ** 2
    )
    return 2.0 * EARTH_RADIUS_M * math.atan2(math.sqrt(a), math.sqrt(max(0.0, 1.0 - a)))


def theoretical_turn_radius_m(airspeed_mps: float, bank_deg: float) -> float:
    """Hitung jari-jari belok teoritis R = v^2 / (g * tan(bank))."""
    if airspeed_mps <= 0:
        raise ValueError("airspeed_mps harus lebih besar dari 0")
    if not (0.0 < bank_deg < 89.0):
        raise ValueError("bank_deg harus berada di antara 0 dan 89 derajat")
    return (airspeed_mps ** 2) / (GRAVITY_MPS2 * math.tan(math.radians(bank_deg)))


def parse_waypoints(text: str) -> list[Waypoint]:
    lines = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    if not lines or lines[0] != "QGC WPL 110":
        raise ValueError("Baris pertama wajib berisi header 'QGC WPL 110'")

    waypoints: list[Waypoint] = []
    for line_no, line in enumerate(lines[1:], start=2):
        parts = line.split()
        if len(parts) != 12:
            raise ValueError(f"Baris {line_no}: butuh 12 kolom, ditemukan {len(parts)}")
        wp = Waypoint(
            index=int(parts[0]),
            current=int(parts[1]),
            frame=int(parts[2]),
            command=int(parts[3]),
            param1=float(parts[4]),
            param2=float(parts[5]),
            param3=float(parts[6]),
            param4=float(parts[7]),
            lat=float(parts[8]),
            lon=float(parts[9]),
            alt=float(parts[10]),
            autocontinue=int(parts[11]),
        )
        waypoints.append(wp)

    if len(waypoints) < 3:
        raise ValueError("Berkas misi minimal harus memiliki home, takeoff, dan loiter")
    expected_indices = list(range(len(waypoints)))
    actual_indices = [w.index for w in waypoints]
    if actual_indices != expected_indices:
        raise ValueError(f"Indeks waypoint harus berurutan {expected_indices}, ditemukan {actual_indices}")
    return waypoints


def parse_params(text: str) -> dict[str, float]:
    params: dict[str, float] = {}
    for line_no, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        sep = "," if "," in line else None
        parts = [p.strip() for p in (line.split(",") if sep else line.split())]
        if len(parts) < 2:
            raise ValueError(f"Baris parameter {line_no} tidak valid: {raw!r}")
        params[parts[0].upper()] = float(parts[1])
    return params


def validate_mission(
    waypoints: list[Waypoint],
    params: dict[str, float] | None = None,
    *,
    target_loiter_dist_m: float = 200.0,
    loiter_dist_tol_m: float = 20.0,
    max_rel_alt_m: float = 50.0,
    min_finish_alt_m: float = 20.0,
    home_finish_radius_m: float = 30.0,
) -> ValidationReport:
    errors: list[str] = []
    warnings: list[str] = []

    home = waypoints[0]
    if home.lat == 0.0 and home.lon == 0.0:
        errors.append("Waypoint 0 (Home) belum memiliki koordinat lintang/bujur yang valid")

    takeoff_wps = [w for w in waypoints[1:] if w.command == CMD_TAKEOFF]
    if not takeoff_wps:
        errors.append("Tidak ditemukan perintah TAKEOFF (command 22)")

    loiter_wps = [w for w in waypoints[1:] if w.command in LOITER_COMMANDS]
    if not loiter_wps:
        errors.append("Tidak ditemukan perintah LOITER (command 17, 18, 19, atau 31)")

    loiter_distances_m: list[float] = []
    for lw in loiter_wps:
        dist = haversine_m(home.lat, home.lon, lw.lat, lw.lon)
        loiter_distances_m.append(round(dist, 2))
        if abs(dist - target_loiter_dist_m) > loiter_dist_tol_m:
            errors.append(
                f"Waypoint {lw.index}: jarak titik loiter ke home {dist:.1f} m "
                f"(di luar rentang {target_loiter_dist_m - loiter_dist_tol_m:.0f}.."
                f"{target_loiter_dist_m + loiter_dist_tol_m:.0f} m)"
            )

    for w in waypoints[1:]:
        if w.frame == 3 and w.alt > max_rel_alt_m:
            errors.append(
                f"Waypoint {w.index}: ketinggian relatif {w.alt:.1f} m melebihi batas {max_rel_alt_m:.1f} m"
            )

    last_wp = waypoints[-1]
    if last_wp.command == CMD_RETURN_TO_LAUNCH:
        rtl_alt = params.get("RTL_ALTITUDE") if params else None
        if rtl_alt is not None and rtl_alt < min_finish_alt_m:
            errors.append(
                f"RTL_ALTITUDE ({rtl_alt:.1f} m) kurang dari tinggi akhir minimum {min_finish_alt_m:.1f} m"
            )
    else:
        finish_dist = haversine_m(home.lat, home.lon, last_wp.lat, last_wp.lon)
        if finish_dist > home_finish_radius_m:
            errors.append(
                f"Waypoint akhir ({last_wp.index}) berjarak {finish_dist:.1f} m dari home "
                f"(wajib <= {home_finish_radius_m:.1f} m atau gunakan RTL)"
            )
        if last_wp.frame == 3 and last_wp.alt < min_finish_alt_m:
            errors.append(
                f"Waypoint akhir ({last_wp.index}) memiliki tinggi {last_wp.alt:.1f} m "
                f"(wajib >= {min_finish_alt_m:.1f} m di atas home)"
            )

    physics_info: dict[str, float] = {}
    if params is not None:
        fence_enable = params.get("FENCE_ENABLE", 0.0)
        if int(fence_enable) != 1:
            errors.append("FENCE_ENABLE wajib bernilai 1")
        fence_alt_max = params.get("FENCE_ALT_MAX")
        if fence_alt_max is not None and fence_alt_max < max_rel_alt_m:
            warnings.append(
                f"FENCE_ALT_MAX ({fence_alt_max:.1f} m) lebih ketat dari batas atas tugas ({max_rel_alt_m:.1f} m)"
            )
        airspeed = params.get("AIRSPEED_CRUISE")
        roll_limit = params.get("ROLL_LIMIT_DEG")
        wp_loiter_rad = params.get("WP_LOITER_RAD")
        if airspeed and roll_limit:
            r_min = theoretical_turn_radius_m(airspeed, roll_limit)
            physics_info["theoretical_min_turn_radius_m"] = round(r_min, 2)
            if wp_loiter_rad is not None and abs(wp_loiter_rad) < r_min:
                warnings.append(
                    f"WP_LOITER_RAD ({abs(wp_loiter_rad):.1f} m) lebih kecil dari jari-jari belok "
                    f"teoritis minimum ({r_min:.1f} m) pada AIRSPEED_CRUISE={airspeed} m/s "
                    f"dan ROLL_LIMIT_DEG={roll_limit} deg"
                )

    return {
        "valid": len(errors) == 0,
        "waypoint_count": len(waypoints),
        "loiter_distances_m": loiter_distances_m,
        "physics": physics_info,
        "errors": errors,
        "warnings": warnings,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Periksa berkas misi QGC WPL 110 dan parameter ArduPlane sesuai aturan Loiter 200 m."
    )
    parser.add_argument("waypoints", type=Path, help="Path berkas .waypoints (QGC WPL 110)")
    parser.add_argument("--param", type=Path, default=None, help="Path berkas .param opsional")
    parser.add_argument("--json", action="store_true", help="Tampilkan keluaran dalam format JSON")
    args = parser.parse_args(argv)

    try:
        wps = parse_waypoints(args.waypoints.read_text(encoding="utf-8"))
        prm = parse_params(args.param.read_text(encoding="utf-8")) if args.param else None
        report = validate_mission(wps, prm)
    except (OSError, ValueError) as exc:
        if args.json:
            print(json.dumps({"valid": False, "errors": [str(exc)], "warnings": []}, indent=2))
        else:
            print(f"GAGAL: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        status = "LOLOS" if report["valid"] else "TIDAK LOLOS"
        print(f"Status: {status} ({report['waypoint_count']} waypoint)")
        if report["loiter_distances_m"]:
            print(f"Jarak titik loiter dari home: {report['loiter_distances_m']} m")
        if report["physics"]:
            r_min = report["physics"]["theoretical_min_turn_radius_m"]
            print(f"Jari-jari belok minimum teoritis: {r_min:.2f} m")
        for w in report["warnings"]:
            print(f"PERINGATAN: {w}")
        for e in report["errors"]:
            print(f"GALAT: {e}")

    return 0 if report["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
