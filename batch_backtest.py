import pandas as pd
import pickle
import numpy as np

# Load model and features
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("feature_cols.pkl", "rb") as f:
    feature_cols = pickle.load(f)

# Load 50-fight dataset
fight_list = pd.read_csv("championship_50_fights.csv")

results = []

for _, row in fight_list.iterrows():

    # Prepare one-row input template
    input_data = pd.DataFrame(np.zeros((1, len(feature_cols))), columns=feature_cols)

    # Fill available columns
    for col in feature_cols:
        if col in row:
            input_data[col] = row[col]

    # Predict probabilities
    probs = model.predict_proba(input_data)[0]
    red_p, blue_p = probs[0], probs[1]

    # Convert to labels
    model_pred = "Red" if red_p > blue_p else "Blue"

    # Compare with real
    correct = model_pred == row["Real Outcome"]

    results.append([
        row["SNo"],
        row["Fight"],
        row["Event"],
        row["Real Outcome"],
        model_pred,
        correct,
        round(red_p, 3),
        round(blue_p, 3)
    ])

# Convert to dataframe
df_out = pd.DataFrame(results, columns=[
    "SNo", "Fight", "Event", "Real Outcome",
    "Model Outcome", "Correct", "RedProb", "BlueProb"
])

accuracy = df_out["Correct"].mean()

# Save Excel
df_out.to_excel("50_fight_backtest_results.xlsx", index=False)

print("✅ 50-Fight Backtest Complete")
print("📊 Accuracy:", round(accuracy, 3))
print("📁 Output saved: 50_fight_backtest_results.xlsx")
