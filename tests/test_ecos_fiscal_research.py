import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

import ecos_fiscal_research as efr


class TestEcosFiscalResearch(unittest.TestCase):
    def test_required_stat_codes_present(self) -> None:
        codes = {spec.stat_code for spec in efr.SERIES_SPECS.values()}
        for required in ("200Y101", "200Y111", "721Y001", "817Y002"):
            self.assertIn(required, codes)

    def test_format_period(self) -> None:
        self.assertEqual(efr.format_period("A", 2024, False), "2024")
        self.assertEqual(efr.format_period("M", 2024, False), "202401")
        self.assertEqual(efr.format_period("M", 2024, True), "202412")
        self.assertEqual(efr.format_period("D", 2024, False), "20240101")
        self.assertEqual(efr.format_period("D", 2024, True), "20241231")

    def test_debt_stabilizing_primary_balance(self) -> None:
        pb = efr.debt_stabilizing_primary_balance(4.0, 3.0, 50.0)
        self.assertAlmostEqual(pb, ((0.04 - 0.03) / 1.03) * 50.0, places=6)

    def test_snowball_effect_sign(self) -> None:
        self.assertGreater(efr.snowball_effect(4.5, 2.5, 50.0), 0.0)
        self.assertLess(efr.snowball_effect(2.0, 4.0, 50.0), 0.0)

    def test_compute_yoy_from_annual_index(self) -> None:
        yoy = efr.compute_yoy_from_annual_index({2022: 100.0, 2023: 103.5})
        self.assertAlmostEqual(yoy[2023], 3.5, places=6)

    def test_monte_carlo_deterministic_and_ordered_percentiles(self) -> None:
        res1 = efr.simulate_debt_trajectory(n_paths=200, horizon_years=10, seed=7)
        res2 = efr.simulate_debt_trajectory(n_paths=200, horizon_years=10, seed=7)
        self.assertEqual(res1["terminal_summary"], res2["terminal_summary"])
        ts = res1["terminal_summary"]
        self.assertLessEqual(ts["p10"], ts["p50"])
        self.assertLessEqual(ts["p50"], ts["p90"])
        self.assertEqual(len(res1["fan_chart"]), 11)

    def test_monte_carlo_validation(self) -> None:
        with self.assertRaises(ValueError):
            efr.simulate_debt_trajectory(spread_phi=1.0)
        with self.assertRaises(ValueError):
            efr.simulate_debt_trajectory(horizon_years=0)

    def test_cli_show_spec_without_api_key(self) -> None:
        env = {k: v for k, v in os.environ.items() if k != "ECOS_API_KEY"}
        proc = subprocess.run(
            [sys.executable, "ecos_fiscal_research.py", "--show-spec"],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
        self.assertEqual(proc.returncode, 0)
        for code in ("200Y101", "200Y111", "721Y001", "817Y002"):
            self.assertIn(code, proc.stdout)

    def test_cli_demo_mode(self) -> None:
        out_dir = Path("_tmp_demo_test_out")
        try:
            proc = subprocess.run(
                [sys.executable, "ecos_fiscal_research.py", "--demo", "--out-dir", str(out_dir)],
                capture_output=True,
                text=True,
                check=True,
            )
            self.assertIn("[DEMO]", proc.stdout)
            sim_file = out_dir / "demo_monte_carlo_debt_paths.json"
            self.assertTrue(sim_file.exists())
            data = json.loads(sim_file.read_text(encoding="utf-8"))
            self.assertIn("terminal_summary", data)
        finally:
            if out_dir.exists():
                for child in out_dir.iterdir():
                    child.unlink()
                out_dir.rmdir()


if __name__ == "__main__":
    unittest.main()
