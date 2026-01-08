class EncouragementEngine:
    @staticmethod
    def get_message(history_df, confidence_score, anxiety_level):
        """
        Generates empathetic, non-judgmental feedback. [cite: 44]
        """
        # Scenario: High Anxiety 
        if "High" in anxiety_level:
            return {
                "message": "It's okay to slow down. One small task today is enough progress.",
                "reason": "Detected high mistake repetition, suggesting overwhelm."
            }
        
        # Scenario: Consistency Streak [cite: 39, 46]
        streak = int(history_df['active'].tail(5).sum())
        if streak >= 3:
            return {
                "message": f"You've shown up {streak} days in a row. That consistency is your superpower!",
                "reason": "Triggered by a 3+ day activity streak."
            }
            
        # Scenario: Improving Confidence [cite: 41, 45]
        if confidence_score > 70:
            return {
                "message": "Your confidence is climbing! You're building a solid foundation.",
                "reason": "Confidence score exceeded threshold of 70."
            }

        return {
            "message": "Remember: You are more than your marks. Keep moving forward.",
            "reason": "Standard supportive message."
        }