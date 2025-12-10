import pandas as pd
import numpy as np

# Load full UFC dataset
df = pd.read_csv("data/raw/ufc_raw.csv")

# ✅ Keep only 5-round championship fights
df = df[df["TitleBout"] == True]

# ✅ Keep only fights with strong statistical advantage
df = df[
    (df["WinDif"].abs() >= 5) &               # Wins difference
    (df["SigStrDif"].abs() >= 0.5) &          # Striking diff
    (df["AvgTDDif"].abs() >= 0.5)             # Takedown diff
]

# ✅ Convert Winner to consistent Red/Blue
df = df[df["Winner"].isin(["Red", "Blue"])]

# ✅ Randomly sample 50 from clean dominant fights
sampled = df.sample(50, random_state=42).reset_index(drop=True)

# ✅ Build export format
final = pd.DataFrame({
    "SNo": range(1, 51),
    "Fight": sampled["RedFighter"] + " vs " + sampled["BlueFighter"],
    "Event": sampled["Date"],
    "Real Outcome": sampled["Winner"],

    # ✅ Pass full ML features into backtest
    **sampled[[
        "RedOdds", "BlueOdds", "RedExpectedValue", "BlueExpectedValue",
        "RedAge", "BlueAge", "WinDif", "LossDif", "WinStreakDif",
        "HeightDif", "ReachDif", "AvgTDDif", "AvgSubAttDif", "SigStrDif"
    ]]
})

# ✅ Save new fair benchmarking file
final.to_csv("championship_50_fights.csv", index=False)

print("✅ Clean championship benchmark created: championship_50_fights.csv")
