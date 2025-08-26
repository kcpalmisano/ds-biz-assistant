
class EmailAgent:
    def compose(self, content_type):
        if "okr" in content_type:
            return (
                "Subject: Q3 OKRs for DS Team\n\n"
                "Team,\n\nHere are the proposed Q3 OKRs based on our retention and experimentation goals.\n"
                "Please review and suggest edits by EOD Friday.\n\n"
                "Thanks,\nCasey"
            )
        elif "weekly update" in content_type or "project status" in content_type:
            return (
                "Subject: Weekly DS Update\n\n"
                "Here’s a quick rundown of this week’s accomplishments, current metrics, and what’s on deck.\n"
                "Let me know if you have questions or would like deeper insights in the next sync.\n\n"
                "Cheers,\nCasey"
            )
        else:
            return "Composed a generic business email summary."
