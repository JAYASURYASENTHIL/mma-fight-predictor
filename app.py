import streamlit as st
import pickle
import pandas as pd
import numpy as np

# ---------- LOAD MODEL ----------
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

with open("feature_cols.pkl", "rb") as f:
    feature_cols = pickle.load(f)

# ---------- PAGE CONFIG ----------
st.set_page_config(page_title="UFC Fight Predictor", layout="wide")

# ---------- STYLE ----------
st.markdown("""
<style>
html, body { background-color: #0b0f19; color: white; }
.card { background: #111827; padding: 25px; border-radius: 18px; box-shadow: 0px 0px 20px rgba(255,255,255,0.03); }
.title { font-size: 38px; font-weight: 900; text-align: center; }
.subtitle { text-align: center; color: #9ca3af; }
</style>
""", unsafe_allow_html=True)

st.markdown("<div class='title'>FIGHT OUTCOME PREDICTION</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>ML-powered winner prediction</div>", unsafe_allow_html=True)
st.divider()

# ================= INPUT =================
left, right = st.columns(2)

with left:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔴 RED CORNER")
    RedAge = st.number_input("Age", 18, 52, 30)
    RedHeight = st.number_input("Height (cm)", 150, 220, 180)
    RedReach = st.number_input("Reach (cm)", 150, 230, 188)
    RedWeight = st.number_input("Weight (lbs)", 115, 265, 170)
    RedSigPct = st.slider("Striking Accuracy %", 0, 100, 50)
    RedTDpct = st.slider("Takedown Accuracy %", 0, 100, 40)
    RedSubAtt = st.slider("Sub Attempts / 15 min", 0.0, 5.0, 1.0)
    RedWins = st.number_input("Total Wins", 0, 50, 15)
    RedKOWins = st.number_input("KO Wins", 0, 30, 6)
    RedSubWins = st.number_input("Submission Wins", 0, 30, 4)
    RedRounds = st.number_input("Total Rounds Fought", 0, 400, 80)
    RedTitles = st.number_input("Title Bouts", 0, 20, 3)
    RedWinStreak = st.number_input("Current Win Streak", 0, 20, 3)
    RedLoseStreak = st.number_input("Current Lose Streak", 0, 20, 0)
    st.markdown("</div>", unsafe_allow_html=True)

with right:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🔵 BLUE CORNER")
    BlueAge = st.number_input("Age ", 18, 52, 29)
    BlueHeight = st.number_input("Height (cm) ", 150, 220, 178)
    BlueReach = st.number_input("Reach (cm) ", 150, 230, 183)
    BlueWeight = st.number_input("Weight (lbs) ", 115, 265, 170)
    BlueSigPct = st.slider("Striking Accuracy % ", 0, 100, 48)
    BlueTDpct = st.slider("Takedown Accuracy % ", 0, 100, 38)
    BlueSubAtt = st.slider("Sub Attempts / 15 min ", 0.0, 5.0, 0.8)
    BlueWins = st.number_input("Total Wins ", 0, 50, 12)
    BlueKOWins = st.number_input("KO Wins ", 0, 30, 5)
    BlueSubWins = st.number_input("Submission Wins ", 0, 30, 3)
    BlueRounds = st.number_input("Total Rounds Fought ", 0, 400, 70)
    BlueTitles = st.number_input("Title Bouts ", 0, 20, 1)
    BlueWinStreak = st.number_input("Current Win Streak ", 0, 20, 2)
    BlueLoseStreak = st.number_input("Current Lose Streak ", 0, 20, 0)
    st.markdown("</div>", unsafe_allow_html=True)

# ================= FEATURE ENGINEERING =================
input_data = pd.DataFrame(np.zeros((1, len(feature_cols))), columns=feature_cols)

feature_map = {
    "RedAge": RedAge, "BlueAge": BlueAge, "AgeDif": RedAge - BlueAge,
    "RedHeightCms": RedHeight, "BlueHeightCms": BlueHeight, "HeightDif": RedHeight - BlueHeight,
    "RedReachCms": RedReach, "BlueReachCms": BlueReach, "ReachDif": RedReach - BlueReach,
    "RedWeightLbs": RedWeight, "BlueWeightLbs": BlueWeight,
    "RedAvgSigStrPct": RedSigPct, "BlueAvgSigStrPct": BlueSigPct, "SigStrDif": RedSigPct - BlueSigPct,
    "RedAvgTDPct": RedTDpct, "BlueAvgTDPct": BlueTDpct, "AvgTDDif": RedTDpct - BlueTDpct,
    "RedAvgSubAtt": RedSubAtt, "BlueAvgSubAtt": BlueSubAtt, "AvgSubAttDif": RedSubAtt - BlueSubAtt,
    "RedWins": RedWins, "BlueWins": BlueWins, "WinDif": RedWins - BlueWins,
    "RedWinsByKO": RedKOWins, "BlueWinsByKO": BlueKOWins, "KODif": RedKOWins - BlueKOWins,
    "RedWinsBySubmission": RedSubWins, "BlueWinsBySubmission": BlueSubWins, "SubDif": RedSubWins - BlueSubWins,
    "RedTotalRoundsFought": RedRounds, "BlueTotalRoundsFought": BlueRounds, "TotalRoundDif": RedRounds - BlueRounds,
    "RedTotalTitleBouts": RedTitles, "BlueTotalTitleBouts": BlueTitles, "TotalTitleBoutDif": RedTitles - BlueTitles,
    "RedCurrentWinStreak": RedWinStreak, "BlueCurrentWinStreak": BlueWinStreak, "WinStreakDif": RedWinStreak - BlueWinStreak,
    "RedCurrentLoseStreak": RedLoseStreak, "BlueCurrentLoseStreak": BlueLoseStreak, "LoseStreakDif": RedLoseStreak - BlueLoseStreak
}

for col, val in feature_map.items():
    if col in input_data.columns:
        input_data[col] = val

# ================= PREDICTION =================
st.divider()

if st.button("🔥 GENERATE FIGHT PREDICTION", use_container_width=True):
    probs = model.predict_proba(input_data)[0]
    red_p, blue_p = probs[0]*100, probs[1]*100

    st.subheader("📊 Fight Forecast")
    col1, col2 = st.columns(2)

    col1.metric("🔴 Red Win %", f"{red_p:.2f}%")
    col2.metric("🔵 Blue Win %", f"{blue_p:.2f}%")

    winner = "RED CORNER" if red_p > blue_p else "BLUE CORNER"
    st.success(f"🏆 {winner} WINS")

    st.progress(int(max(red_p, blue_p)))
