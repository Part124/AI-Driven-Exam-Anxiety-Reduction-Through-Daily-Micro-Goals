import pandas as pd
import random

class GoalEngine:
    def __init__(self):
        # Sample topics to simulate syllabus
        self.syllabus = ["Algebra", "Calculus", "Probability", "Mechanics", "Optics"]

    def generate_daily_goals(self, student_performance):
        """
        Logic: Select topics where performance is low or consistency is needed.
        Ensures goals are small and time-boxed (20-30 mins).
        """
        goals = []
        # Goal 1: Revision based on low score
        weak_topic = student_performance.sort_values(by='score').iloc[0]['topic']
        goals.append({
            "task": f"Review 3 key formulas in {weak_topic}",
            "duration": "15 mins",
            "type": "Revision"
        })
        
        # Goal 2: Low-pressure practice
        goals.append({
            "task": f"Solve 2 medium difficulty questions from {random.choice(self.syllabus)}",
            "duration": "20 mins",
            "type": "Practice"
        })
        
        # Goal 3: Habit building
        goals.append({
            "task": "Quickly scan today's class notes",
            "duration": "10 mins",
            "type": "Consistency"
        })
        return goals[:3] # Return 2-3 goals as per requirement [cite: 29]