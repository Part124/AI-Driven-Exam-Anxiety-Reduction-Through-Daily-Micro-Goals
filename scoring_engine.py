import numpy as np
import pandas as pd

class ScoringEngine:
    @staticmethod
    def calculate_confidence_score(history_df):
        """
        Anxiety-Centric Scoring Logic:
        Consistency (40%) + Mistake Reduction (30%) + Effort Stability (30%)
        """
        if history_df.empty or len(history_df) < 2:
            return 50.0
        
        # 1. Consistency: Last 7 days activity ratio [cite: 39]
        recent_activity = history_df['active'].tail(7)
        consistency_score = (recent_activity.sum() / len(recent_activity)) * 100

        # 2. Mistake Reduction: Trend of 'mistakes_repeated' [cite: 37]
        # Lower mistakes = Higher confidence
        mistake_trend = np.diff(history_df['mistakes_repeated'].values)
        improvement = -mistake_trend.mean() # Negative slope is good
        mistake_score = max(0, min(100, 50 + (improvement * 10)))

        # 3. Anxiety Signal (Effort Stability): 
        # Detect sudden drop in time spent which indicates overwhelm/anxiety
        avg_time = history_df['time_spent'].mean()
        last_time = history_df.iloc[-1]['time_spent']
        
        if last_time < (avg_time * 0.5) and last_time > 0:
            # Anxiety Signal Detected: Effort dropped by >50%
            stability_penalty = 20 
        else:
            stability_penalty = 0
            
        effort_score = max(0, min(100, (last_time / 60) * 100)) - stability_penalty

        # Final Weighted Score [cite: 17, 41]
        final_score = (0.4 * consistency_score) + (0.3 * mistake_score) + (0.3 * effort_score)
        return round(float(final_score), 2)

    @staticmethod
    def detect_anxiety_level(history_df):
        """
        Returns a qualitative anxiety status based on data patterns. [cite: 19]
        """
        if history_df.empty: return "Unknown"
        
        recent = history_df.tail(3)
        # Signal 1: Repeated high mistakes on same topic [cite: 37]
        # Signal 2: Declining time spent despite active status 
        
        if recent['mistakes_repeated'].mean() > 10:
            return "High - Topic Overload"
        elif recent['time_spent'].iloc[-1] < recent['time_spent'].iloc[-2]:
            return "Moderate - Possible Burnout"
        else:
            return "Low - Focused"