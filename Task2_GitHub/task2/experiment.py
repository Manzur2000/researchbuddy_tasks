
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from grasp import run_trial, model

results_dir = Path("../results")
results_dir.mkdir(exist_ok=True)

rng = np.random.default_rng(42)

rows = []
samples = []
trajectories = []

for i in range(20):

    if i < 10:
        x, y = rng.uniform(-.01, .01, 2)
        group = "Near-centre"

    else:
        x = rng.choice([-1, 1]) * rng.uniform(.06, .09)
        y = rng.uniform(-.01, .01)
        group = "Off-centre"

    row = run_trial(float(x), float(y))

    heights = row.pop("heights")

    row["trial"] = i + 1
    row["group"] = group

    rows.append(row)

    time = np.arange(len(heights)) * model.opt.timestep

    trajectories.append((row.copy(), time, heights))

    for t, h in zip(time, heights):
        samples.append({
            "trial": i + 1,
            "time_s": t,
            "height_m": h
        })

    print("Trial", i + 1, "Success:", row["success"])


# Save trial results
df = pd.DataFrame(rows)

columns = [
    "trial", "x", "y", "initial_z",
    "final_z", "min_hold_z",
    "left_contact", "right_contact",
    "success", "group",
    "left_close", "right_close"
]

df = df[columns]

df.to_csv(results_dir / "grasp_trials.csv", index=False)

pd.DataFrame(samples).to_csv(
    results_dir / "grasp_height_samples.csv",
    index=False
)

print("Success rate (%):", 100 * df["success"].mean())


# Plot 1: Height versus time
plt.figure(figsize=(9, 5))

for status in [True, False]:

    selected = next(
        (item for item in trajectories
         if item[0]["success"] == status),
        None
    )

    if selected is None:
        print("No trial available for success =", status)
        continue

    row, time, heights = selected

    label = "Successful grasp" if status else "Failed grasp"

    plt.plot(time, heights, label=label)

    plt.axhline(
        row["initial_z"] + .05,
        linestyle="--",
        label=label + " threshold"
    )

plt.xlabel("Time (s)")
plt.ylabel("Cube height (m)")
plt.title("Cube height during grasp trials")
plt.legend()
plt.grid(alpha=.3)
plt.tight_layout()
plt.savefig(results_dir / "height_vs_time.png", dpi=300)
plt.close()


# Plot 2: Success rate by group
rates = df.groupby("group")["success"].mean() * 100

plt.figure(figsize=(7, 5))
rates.plot(kind="bar")
plt.ylabel("Success rate (%)")
plt.xlabel("Cube position")
plt.title("Grasp success rate by position")
plt.ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig(results_dir / "success_rate.png", dpi=300)
plt.close()

print(rates)
print("Results saved successfully.")
