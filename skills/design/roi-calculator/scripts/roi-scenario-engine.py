#!/usr/bin/env python3
"""Compute Conservative/Base/Best 3-year ROI %, payback months, and NPV from JSON inputs."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REQUIRED_SCENARIOS = ("conservative", "base", "best")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Compute 3-year ROI %, payback months, and NPV across conservative/base/best scenarios."
    )
    parser.add_argument("json_path", help="Path to roi-scenario-inputs.json")
    parser.add_argument("--json", action="store_true", help="Emit JSON output")
    args = parser.parse_args()

    path = Path(args.json_path)
    if not path.is_file():
        print(f"Error: input JSON not found: {path}", file=sys.stderr)
        return 2

    try:
        raw = path.read_text(encoding="utf-8", errors="strict")
        if not raw.strip():
            raise ValueError("Input JSON is empty")
        data = json.loads(raw)
        if not isinstance(data, dict):
            raise ValueError("Input JSON must be an object")

        discount_rate = float(data["discount_rate_pct"]) / 100.0
        horizon = int(data.get("horizon_years", 3))
        annual_cost = float(data["annual_solution_cost_usd"])
        impl_cost = float(data.get("implementation_cost_year0_usd", 0.0))
        baseline = float(data["baseline_annual_problem_cost_usd"])
        scenarios = data["scenarios"]

        if baseline <= 0:
            raise ValueError(f"baseline_annual_problem_cost_usd must be > 0 (got {baseline})")
        if annual_cost <= 0 or impl_cost < 0 or horizon != 3 or discount_rate < 0:
            raise ValueError("Invalid cost, horizon (must be 3), or discount_rate")
        if not isinstance(scenarios, dict):
            raise ValueError("scenarios must be an object")
        for key in REQUIRED_SCENARIOS:
            if key not in scenarios or not isinstance(scenarios[key], dict):
                raise ValueError(f"Missing sensitivity scenario: {key}")
            r_pct = float(scenarios[key]["realization_pct"])
            ramp = float(scenarios[key]["ramp_year1_factor"])
            if r_pct <= 0 or r_pct > 100 or ramp <= 0 or ramp > 1.0:
                raise ValueError(f"Invalid sensitivity parameters in scenario '{key}'")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError) as exc:
        print(f"Error: malformed or invalid ROI input JSON: {exc}", file=sys.stderr)
        return 2

    results: dict[str, dict[str, float]] = {}
    failing_scenarios: list[str] = []

    for name in REQUIRED_SCENARIOS:
        sc = scenarios[name]
        realization = float(sc["realization_pct"]) / 100.0
        y1_ramp = float(sc["ramp_year1_factor"])

        full_annual_benefit = baseline * realization
        benefits = [
            full_annual_benefit * y1_ramp,
            full_annual_benefit,
            full_annual_benefit,
        ]
        costs = [annual_cost, annual_cost, annual_cost]
        net_flows = [b - c for b, c in zip(benefits, costs)]

        total_benefit_3y = sum(benefits)
        total_cost_3y = impl_cost + sum(costs)
        roi_3y_pct = ((total_benefit_3y - total_cost_3y) / total_cost_3y) * 100.0

        npv = -impl_cost + sum(cf / ((1.0 + discount_rate) ** yr) for yr, cf in enumerate(net_flows, start=1))

        y1_net = net_flows[0]
        if y1_net > 0:
            monthly_net = benefits[0] / 12.0 - (annual_cost / 12.0)
            payback_months = (impl_cost / monthly_net) if monthly_net > 0 else 999.0
            # Include full Y1 cost recovery: (impl_cost + annual_cost) / (benefits[0] / 12)
            payback_months = ((impl_cost + annual_cost) / (benefits[0] / 12.0))
        else:
            payback_months = 999.0

        if roi_3y_pct <= 0 or npv <= 0:
            failing_scenarios.append(f"{name}: ROI={roi_3y_pct:.1f}%, NPV=${npv:,.0f}")

        results[name] = {
            "year1_benefit_usd": round(benefits[0], 2),
            "steady_annual_benefit_usd": round(full_annual_benefit, 2),
            "total_3y_benefit_usd": round(total_benefit_3y, 2),
            "total_3y_cost_usd": round(total_cost_3y, 2),
            "roi_3y_pct": round(roi_3y_pct, 2),
            "payback_months": round(payback_months, 2),
            "npv_3y_usd": round(npv, 2),
        }

    gate_passed = len(failing_scenarios) == 0
    payload = {
        "prospect_name": data.get("prospect_name", "Prospect"),
        "discount_rate_pct": data["discount_rate_pct"],
        "baseline_annual_problem_cost_usd": baseline,
        "all_scenarios_positive": gate_passed,
        "scenarios": results,
    }

    if args.json:
        print(json.dumps(payload, indent=2))
    else:
        print(
            f"ROI Scenario Engine: {payload['prospect_name']} "
            f"(Baseline=${baseline:,.0f}/yr | Discount={data['discount_rate_pct']}%)"
        )
        for name in REQUIRED_SCENARIOS:
            r = results[name]
            print(
                f"  - {name.capitalize():12s}: 3Y_ROI={r['roi_3y_pct']:>6.1f}% | "
                f"Payback={r['payback_months']:>4.1f} mo | 3Y_NPV=${r['npv_3y_usd']:>10,.0f}"
            )
        if not gate_passed:
            print("FAIL: non-positive ROI/NPV in: " + "; ".join(failing_scenarios), file=sys.stderr)

    return 0 if gate_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
