import pandas as pd
import numpy as np
from datetime import datetime, timedelta

class FinanceAIEngine:
    @staticmethod
    def generate_insights(user, transactions, reminders):
        if not transactions:
            return {
                "prediction": "Not enough data to predict next month's expenses yet.",
                "advice": "Start logging your daily expenses and income to unlock custom AI financial optimizations.",
                "status": "neutral",
                "suggestions": ["Add your first transaction", "Set up recurring bill reminders"]
            }

        # Load into DataFrame
        df = pd.DataFrame([{
            'type': t.type,
            'amount': t.amount,
            'category': t.category,
            'date': pd.to_datetime(t.date)
        } for t in transactions])

        total_income = df[df['type'] == 'income']['amount'].sum()
        total_expense = df[df['type'] == 'expense']['amount'].sum()
        
        # 1. Spending Prediction (Linear Trend Approximation / Moving Average)
        current_month = datetime.now().month
        monthly_expenses = df[(df['type'] == 'expense') & (df['date'].dt.month == current_month)]['amount'].sum()
        
        predicted_expense = monthly_expenses * 1.12 # Basic weight assumption for safety limit
        
        # 2. Overspending Detection
        status = "good"
        advice = "Your cash flow looks healthy. You're maintaining a sustainable saving rate."
        suggestions = []

        if user.monthly_budget > 0:
            budget_threshold = user.monthly_budget
            if monthly_expenses > budget_threshold:
                status = "danger"
                advice = f"Alert: You have exceeded your set monthly budget of {user.currency}{budget_threshold} by {user.currency}{round(monthly_expenses - budget_threshold, 2)}!"
                suggestions.append("Pause non-essential shopping instantly.")
            elif monthly_expenses > (budget_threshold * 0.8):
                status = "warning"
                advice = f"Caution: You have utilized over 80% of your allocated budget safety zone."
                suggestions.append("Postpone high-value luxury purchases until next month.")

        # 3. Smart Category Analysis
        expense_df = df[df['type'] == 'expense']
        if not expense_df.empty:
            top_category = expense_df.groupby('category')['amount'].sum().idxmax()
            top_cat_amount = expense_df.groupby('category')['amount'].sum().max()
            
            if top_category in ['Shopping', 'Entertainment', 'Food'] and top_cat_amount > (total_income * 0.3):
                status = "warning"
                advice = f"AI Analysis shows significant leakage in discretionary categories: Aggressive spending detected in '{top_category}'."
                suggestions.append(f"Cap your '{top_category}' allocations strictly to 15% of your income.")

        # 4. Savings Recommendations
        savings = total_income - total_expense
        if savings > 0:
            suggestions.append(f"Invest {user.currency}{round(savings * 0.4, 2)} into low-risk index funds or fixed deposits immediately.")
            suggestions.append(f"Move {user.currency}{round(savings * 0.2, 2)} to a dedicated high-yield emergency wallet account.")
        else:
            suggestions.append("Audit all premium subscriptions and cancel unused trials.")

        return {
            "prediction": f"Based on your patterns, your estimated upcoming monthly expenditure is {user.currency}{round(predicted_expense, 2)}.",
            "advice": advice,
            "status": status,
            "suggestions": suggestions[:3]
        }