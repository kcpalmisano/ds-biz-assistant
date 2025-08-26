class PlannerAgent:
    def plan(self, user_input):
        user_input = user_input.lower()

        if "a/b test" in user_input:
            return [
                {"agent": "analysis", "task": "Run A/B test analysis", "details": "ab_test_results.csv"},
                {"agent": "writer", "task": "Summarize A/B test results", "details": "ab_test_summary"},
                {"agent": "slide", "task": "Create A/B test presentation", "details": "ab_test_summary"}
            ]

        elif "okr" in user_input:
            return [
                {"agent": "writer", "task": "Generate OKRs", "details": user_input},
                {"agent": "email", "task": "Send OKR summary email", "details": user_input}
            ]

        elif any(keyword in user_input for keyword in [
             "weekly update", "project status", "data science update", "this week", "weekly summary", "team progress"
        ]):
            return [
                {"agent": "writer", "task": "Generate weekly update", "details": "weekly_update.csv"},
                {"agent": "email", "task": "Send project update", "details": "This week's project update"}
            ]


        else:
            return [
                {"agent": "writer", "task": "General writing task", "details": user_input}
            ]

