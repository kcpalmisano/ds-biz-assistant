

from agents.planner import PlannerAgent
from agents.analysis import AnalysisAgent
from agents.writer import WriterAgent
from agents.slide_creator import SlideCreatorAgent
from agents.scheduler import SchedulerAgent
from agents.email_agent import EmailAgent
import os
from datetime import datetime

if __name__ == "__main__":
    user_input = input("What would you like the assistant to do?\n")

    os.makedirs("outputs", exist_ok=True)
    planner = PlannerAgent()
    tasks = planner.plan(user_input)

    summary_text = ""
    timestamp = datetime.now().strftime("%Y-%m-%d")

    for task in tasks:
        print(f"\nExecuting task: {task['task']}")

        if task['agent'] == "analysis":
            analysis = AnalysisAgent()
            result = analysis.perform_analysis(task['details'])

        elif task['agent'] == "writer":
            writer = WriterAgent()
            # task['details'] must be the CSV filename
            result = writer.write(task['details'])
            summary_text = result

            with open(f"outputs/summary_{timestamp}.md", "w") as f:
                f.write(summary_text)

        elif task['agent'] == "slide":
            slide = SlideCreatorAgent()
            result = slide.create_slides(summary_text)

        elif task['agent'] == "scheduler":
            scheduler = SchedulerAgent()
            result = scheduler.schedule(task['details'])

        elif task['agent'] == "email":
            email = EmailAgent()
            result = email.compose(task['details'])
            with open(f"outputs/email_{timestamp}.txt", "w") as f:
                f.write(result)

        else:
            result = "Agent not recognized."

        print(f"\nResult:\n{result}")




# --- Prompt Examples --- #
# 1. "Summarize our latest A/B test and create slides."
# 2. "Generate this week's data science update with project status and next steps."
# 3. "Generate Q3 OKRs for a DS team focused on retention and experimentation."