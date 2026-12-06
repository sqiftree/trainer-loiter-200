from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from tools.validate_mission import (
    haversine_m,
    main,
    parse_params,
    parse_waypoints,
    theoretical_turn_radius_m,
    validate_mission,
)

BASELINE_WP = REPO_ROOT / "contoh" / "baseline.waypoints"
BASELINE_PARAM = REPO_ROOT / "contoh" / "baseline.param"


class ValidateMissionTests(unittest.TestCase):
    def test_baseline_files_pass_validation(self) -> None:
        wps = parse_waypoints(BASELINE_WP.read_text(encoding="utf-8"))
        params = parse_params(BASELINE_PARAM.read_text(encoding="utf-8"))
        report = validate_mission(wps, params)
        self.assertTrue(report["valid"], msg=report["errors"])
        self.assertEqual(report["waypoint_count"], 4)
        self.assertEqual(len(report["loiter_distances_m"]), 1)
        self.assertAlmostEqual(report["loiter_distances_m"][0], 200.0, delta=2.0)

    def test_cli_returns_zero_on_baseline(self) -> None:
        rc = main([str(BASELINE_WP), "--param", str(BASELINE_PARAM), "--json"])
        self.assertEqual(rc, 0)

    def test_rejects_missing_header(self) -> None:
        with self.assertRaisesRegex(ValueError, "QGC WPL 110"):
            parse_waypoints("0 1 0 16 0 0 0 0 -35.36 149.16 584 1\n")

    def test_rejects_excess_relative_altitude(self) -> None:
        raw = (
            "QGC WPL 110\n"
            "0\t1\t0\t16\t0\t0\t0\t0\t-35.363261\t149.165230\t584\t1\n"
            "1\t0\t3\t22\t15\t0\t0\t0\t0\t0\t65\t1\n"
            "2\t0\t3\t19\t60\t0\t1\t0\t-35.361464\t149.165230\t40\t1\n"
            "3\t0\t3\t16\t0\t0\t0\t0\t-35.363261\t149.165230\t40\t1\n"
        )
        report = validate_mission(parse_waypoints(raw))
        self.assertFalse(report["valid"])
        self.assertTrue(any("melebihi batas 50.0 m" in e for e in report["errors"]))

    def test_rejects_finish_below_minimum_altitude(self) -> None:
        raw = (
            "QGC WPL 110\n"
            "0\t1\t0\t16\t0\t0\t0\t0\t-35.363261\t149.165230\t584\t1\n"
            "1\t0\t3\t22\t15\t0\t0\t0\t0\t0\t40\t1\n"
            "2\t0\t3\t18\t1\t0\t30\t0\t-35.361464\t149.165230\t40\t1\n"
            "3\t0\t3\t16\t0\t0\t0\t0\t-35.363261\t149.165230\t10\t1\n"
        )
        report = validate_mission(parse_waypoints(raw))
        self.assertFalse(report["valid"])
        self.assertTrue(any("wajib >= 20.0 m" in e for e in report["errors"]))

    def test_rejects_disabled_fence_and_warns_tight_loiter_radius(self) -> None:
        wps = parse_waypoints(BASELINE_WP.read_text(encoding="utf-8"))
        params = parse_params("FENCE_ENABLE,0\nAIRSPEED_CRUISE,18\nROLL_LIMIT_DEG,25\nWP_LOITER_RAD,20\n")
        report = validate_mission(wps, params)
        self.assertFalse(report["valid"])
        self.assertTrue(any("FENCE_ENABLE" in e for e in report["errors"]))
        self.assertTrue(any("WP_LOITER_RAD" in w for w in report["warnings"]))

    def test_turn_radius_formula_matches_hand_calc(self) -> None:
        # v = 10.5 m/s, bank = 30 deg -> R = 110.25 / (9.80665 * tan(30)) ~= 19.47 m
        r = theoretical_turn_radius_m(10.5, 30.0)
        self.assertAlmostEqual(r, 19.47, places=2)
        dist = haversine_m(-35.363261, 149.165230, -35.361464, 149.165230)
        self.assertAlmostEqual(dist, 199.8, delta=0.5)


if __name__ == "__main__":
    unittest.main()
