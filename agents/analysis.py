import pandas as pd
from scipy import stats


class AnalysisAgent:
    def perform_analysis(self, csv_path):
        try:
            df = pd.read_csv(f"data/{csv_path}")
            group_a = df[df['group'] == 'A']['metric']
            group_b = df[df['group'] == 'B']['metric']
            t_stat, p_val = stats.ttest_ind(group_a, group_b)
            return f"T-test results:\nT-statistic = {t_stat:.4f}\nP-value = {p_val:.4f}"
        except Exception as e:
            return f"Error in analysis: {str(e)}"