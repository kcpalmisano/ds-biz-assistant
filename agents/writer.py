import pandas as pd

class WriterAgent:
    def write(self, csv_filename):
        try:
            df = pd.read_csv(f"data/{csv_filename}")

            summary = "# Weekly Update\n\n"

            # Highlights
            highlights = df['highlight'].dropna().tolist()
            if highlights:
                summary += "## Highlights\n"
                for item in highlights:
                    summary += f"- {item}\n"
                summary += "\n"

            # Metrics
            metrics = df['metric'].dropna().tolist()
            if metrics:
                summary += "## Metrics\n"
                for item in metrics:
                    summary += f"- {item}\n"
                summary += "\n"

            # Project Status Table
            summary += "## Project Status\n\n"
            summary += "| Project | Status | Owner |\n|---------|--------|-------|\n"
            for _, row in df.iterrows():
                status = row['status']
                icon = "✅" if status == "Completed" else "🟡" if status == "In Progress" else "⏳"
                summary += f"| {row['project']} | {icon} {status} | {row['owner']} |\n"

            # Next Steps
            next_steps = df['next_step'].dropna().tolist()
            if next_steps:
                summary += "\n## Next Steps\n"
                for step in next_steps:
                    summary += f"- {step}\n"

            return summary

        except Exception as e:
            return f"Error reading or generating summary from CSV: {e}"


