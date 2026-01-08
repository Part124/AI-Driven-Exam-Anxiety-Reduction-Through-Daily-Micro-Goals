import os
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException
import uvicorn

# ================================
# APP INITIALIZATION (ENHANCED)
# ================================

app = FastAPI(
    title="Theta Dynamics – MindEase AI System",
    description="""
    AI-driven system to reduce exam anxiety using:
    - Daily micro-goals
    - Confidence scoring
    - Anxiety signal detection
    - Explainable encouragement

    Focus: emotional safety, not competition.
    """,
    version="1.0"
)

# ================================
# DATA PATH CONFIG
# ================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "data", "student_history.csv")

# ================================
# DATA PROCESSING (UNCHANGED)
# ================================

def get_processed_data(student_id):
    """Loads and cleans mock data to ensure calculations work."""
    if not os.path.exists(DATA_PATH):
        return None
    
    # Load sample/mock data
    df = pd.read_csv(DATA_PATH)
    df.columns = df.columns.str.strip()
    
    # Ensure numeric types for accuracy
    cols_to_fix = ['score', 'time_spent', 'active']
    for col in cols_to_fix:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
            
    return df[df['student_id'] == student_id]

# ================================
# CORE DASHBOARD ENDPOINT (UNCHANGED)
# ================================

@app.get("/dashboard/{student_id}", tags=["Core Dashboard"])
async def get_dashboard(student_id: int):
    student_df = get_processed_data(student_id)
    
    if student_df is None or student_df.empty:
        raise HTTPException(status_code=404, detail="Student ID not found.")

    # Daily Micro-Goal Engine (UNCHANGED)
    goals = [
        {"task": "Quickly review 3 formulas from last session", "duration": "15 mins"},
        {"task": "Solve 2 medium questions (no timer)", "duration": "20 mins"}
    ]

    # Confidence Score & Anxiety Signals (UNCHANGED)
    consistency = (student_df['active'].tail(7).sum() / 7) * 100
    avg_score = student_df['score'].mean()
    confidence = round((0.6 * consistency) + (0.4 * avg_score), 2)

    # Anxiety Signal (UNCHANGED)
    avg_effort = student_df['time_spent'].mean()
    last_effort = student_df['time_spent'].iloc[-1]
    anxiety = "Moderate" if last_effort < (avg_effort * 0.5) else "Low"

    # Encouragement Engine (UNCHANGED)
    if anxiety == "Moderate":
        msg = "Consistency matters more than speed. You're on track."
        reason = "Detected a sudden drop in time spent."
    else:
        msg = "Your accuracy is improving—keep that momentum!"
        reason = "Calculated from positive performance trends."

    return {
        "confidence_score": confidence,
        "anxiety_level": anxiety,
        "daily_goals": goals,
        "encouragement": msg,
        "explanation": reason,
        "streak": int(student_df['active'].tail(5).sum())
    }

# =====================================================
# 🔹 ADDITIONAL FEATURES (NEW – SAFE & ADDITIVE)
# =====================================================

# ----------------
# HEALTH CHECK
# ----------------
@app.get("/health", tags=["System"])
def health_check():
    """Backend health verification for demos."""
    return {
        "status": "running",
        "message": "MindEase backend is active and stable."
    }

# ----------------
# STUDENT SUMMARY
# ----------------
@app.get("/student-summary/{student_id}", tags=["Insights"])
def student_summary(student_id: int):
    """
    High-level student engagement summary.
    Does NOT affect dashboard logic.
    """
    df = get_processed_data(student_id)

    if df is None or df.empty:
        raise HTTPException(status_code=404, detail="Student ID not found.")

    avg_score = round(df['score'].mean(), 2)
    total_days = df.shape[0]
    active_days = int(df['active'].sum())

    return {
        "average_score": avg_score,
        "days_tracked": total_days,
        "active_days": active_days,
        "engagement_level": "High" if active_days > total_days * 0.7 else "Moderate"
    }

# ----------------
# DAILY REFLECTION
# ----------------
@app.get("/daily-reflection/{student_id}", tags=["Wellbeing"])
def daily_reflection(student_id: int):
    """
    Calm, explainable daily reflection message.
    Separate from encouragement logic.
    """
    df = get_processed_data(student_id)

    if df is None or df.empty:
        raise HTTPException(status_code=404, detail="Student ID not found.")

    last_score = df['score'].iloc[-1]
    avg_score = df['score'].mean()

    if last_score >= avg_score:
        reflection = "Today shows steady progress. Trust your preparation."
        reason = "Latest performance is at or above personal average."
    else:
        reflection = "Not every day is perfect. Showing up still matters."
        reason = "Normal score variation detected."

    return {
        "reflection_message": reflection,
        "why_this_message": reason
    }

# ----------------
# CONFIDENCE BAND EXPLANATION
# ----------------
@app.get("/confidence-band/{student_id}", tags=["Explainability"])
def confidence_band(student_id: int):
    """
    Explains what the confidence score range means.
    Score calculation remains unchanged.
    """
    df = get_processed_data(student_id)

    if df is None or df.empty:
        raise HTTPException(status_code=404, detail="Student ID not found.")

    consistency = (df['active'].tail(7).sum() / 7) * 100
    avg_score = df['score'].mean()
    confidence = (0.6 * consistency) + (0.4 * avg_score)

    if confidence >= 75:
        band = "High Confidence"
        meaning = "You are well-prepared and emotionally steady."
    elif confidence >= 50:
        band = "Building Confidence"
        meaning = "Consistency is forming. Focus on small wins."
    else:
        band = "Early Confidence"
        meaning = "This phase is about habit-building, not pressure."

    return {
        "confidence_band": band,
        "meaning": meaning
    }

# ================================
# SERVER START
# ================================

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
