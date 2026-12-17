from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"


def main():
    rng = np.random.default_rng(59)
    n = 700
    suppliers = rng.choice(["Northstar", "Pioneer", "Summit", "Harbor", "Cedar"], n)
    promised = rng.integers(3, 16, n)
    supplier_effect = pd.Series(suppliers).map({"Northstar": -1.0, "Pioneer": 1.0, "Summit": 0.0, "Harbor": 2.0, "Cedar": -0.5}).to_numpy()
    actual = np.maximum(1, np.rint(promised + supplier_effect + rng.normal(0, 3, n))).astype(int)
    ordered = rng.integers(20, 500, n)
    defect_rate = rng.beta(1.3, 65, n)
    defects = rng.binomial(ordered, defect_rate)
    df = pd.DataFrame({"supplier": suppliers, "promised_days": promised, "actual_days": actual, "units_received": ordered, "defective_units": defects, "freight_cost": np.round(rng.uniform(80, 1200, n), 2)})
    df["on_time"] = df.actual_days <= df.promised_days
    df["late_days"] = (df.actual_days - df.promised_days).clip(lower=0)
    scorecard = df.groupby("supplier", as_index=False).agg(shipments=("on_time", "size"), on_time_rate=("on_time", "mean"), avg_lead_days=("actual_days", "mean"), avg_late_days=("late_days", "mean"), units=("units_received", "sum"), defects=("defective_units", "sum"), freight_cost=("freight_cost", "sum"))
    scorecard["defect_rate"] = scorecard.defects / scorecard.units
    OUT.mkdir(exist_ok=True)
    scorecard.to_csv(OUT / "supplier_scorecard.csv", index=False)
    df.to_csv(OUT / "synthetic_shipments.csv", index=False)
    ax = scorecard.sort_values("on_time_rate").plot.barh(x="supplier", y="on_time_rate", legend=False, title="On-time delivery by supplier (synthetic)", color="#4e79a7")
    ax.set_xlabel("On-time rate")
    ax.figure.tight_layout()
    ax.figure.savefig(OUT / "supplier_ontime.png", dpi=150)
    plt.close(ax.figure)
    print(scorecard.sort_values("on_time_rate", ascending=False).to_string(index=False))


if __name__ == "__main__":
    main()
