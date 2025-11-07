"""
Utility Functions Module
Contains helper functions for data visualization, calculations, and formatting.
"""

import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
from datetime import datetime

def format_currency(amount):
    """Format a number as currency with dollar sign and commas."""
    return f"${amount:,.2f}"

def create_expense_pie_chart(expense_data):
    """Create a pie chart showing expense distribution by category."""
    category_totals = expense_data.groupby('category')['amount'].sum()
    
    fig = px.pie(
        values=category_totals.values,
        names=category_totals.index,
        title="Expense Distribution by Category",
        hole=0.3
    )
    
    fig.update_traces(
        textposition='inside',
        textinfo='percent+label',
        hovertemplate='<b>%{label}</b><br>Amount: $%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
    )
    
    return fig

def create_spending_trend(transactions):
    """Create a line chart showing spending trends over time."""
    # Group by date and type
    daily_data = transactions.groupby([pd.to_datetime(transactions['date']).dt.date, 'type'])['amount'].sum().unstack(fill_value=0)
    
    fig = go.Figure()
    
    if 'Expense' in daily_data.columns:
        fig.add_trace(go.Scatter(
            x=daily_data.index,
            y=daily_data['Expense'],
            mode='lines+markers',
            name='Expenses',
            line=dict(color='red', width=2)
        ))
    
    if 'Income' in daily_data.columns:
        fig.add_trace(go.Scatter(
            x=daily_data.index,
            y=daily_data['Income'],
            mode='lines+markers',
            name='Income',
            line=dict(color='green', width=2)
        ))
    
    fig.update_layout(
        title="Daily Income and Expenses Trend",
        xaxis_title="Date",
        yaxis_title="Amount ($)",
        hovermode='x unified',
        showlegend=True
    )
    
    return fig

def calculate_budget_status(transactions, budgets):
    """Calculate how much has been spent against each budget."""
    # Filter for expense transactions only
    expense_data = transactions[transactions['type'] == 'Expense']
    
    # Group expenses by category
    spent_by_category = expense_data.groupby('category')['amount'].sum()
    
    # Merge with budgets
    budget_status = budgets.copy()
    budget_status['spent'] = budget_status['category'].map(spent_by_category).fillna(0)
    
    return budget_status

def create_category_comparison_chart(transactions, budgets):
    """Create a bar chart comparing budget vs actual spending by category."""
    budget_status = calculate_budget_status(transactions, budgets)
    
    fig = go.Figure()
    
    fig.add_trace(go.Bar(
        x=budget_status['category'],
        y=budget_status['budget'],
        name='Budget',
        marker_color='lightblue'
    ))
    
    fig.add_trace(go.Bar(
        x=budget_status['category'],
        y=budget_status['spent'],
        name='Spent',
        marker_color='coral'
    ))
    
    fig.update_layout(
        title="Budget vs Actual Spending by Category",
        xaxis_title="Category",
        yaxis_title="Amount ($)",
        barmode='group',
        hovermode='x unified'
    )
    
    return fig

def calculate_savings_rate(transactions, period='monthly'):
    """Calculate the savings rate for a given period."""
    income = transactions[transactions['type'] == 'Income']['amount'].sum()
    expenses = transactions[transactions['type'] == 'Expense']['amount'].sum()
    
    if income == 0:
        return 0
    
    savings = income - expenses
    savings_rate = (savings / income) * 100
    
    return round(savings_rate, 2)

def get_top_expenses(transactions, n=5):
    """Get the top N expense categories by total amount."""
    expense_data = transactions[transactions['type'] == 'Expense']
    top_expenses = expense_data.groupby('category')['amount'].sum().sort_values(ascending=False).head(n)
    
    return top_expenses

def calculate_monthly_average(transactions, transaction_type='Expense'):
    """Calculate the monthly average for income or expenses."""
    filtered = transactions[transactions['type'] == transaction_type].copy()
    
    if filtered.empty:
        return 0
    
    filtered['month'] = pd.to_datetime(filtered['date']).dt.to_period('M')
    monthly_totals = filtered.groupby('month')['amount'].sum()
    
    return monthly_totals.mean()

def create_monthly_summary_chart(transactions):
    """Create a grouped bar chart for monthly income and expenses."""
    transactions['month'] = pd.to_datetime(transactions['date']).dt.to_period('M')
    
    monthly_data = transactions.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)
    
    fig = go.Figure()
    
    if 'Income' in monthly_data.columns:
        fig.add_trace(go.Bar(
            x=monthly_data.index.astype(str),
            y=monthly_data['Income'],
            name='Income',
            marker_color='green'
        ))
    
    if 'Expense' in monthly_data.columns:
        fig.add_trace(go.Bar(
            x=monthly_data.index.astype(str),
            y=monthly_data['Expense'],
            name='Expenses',
            marker_color='red'
        ))
    
    fig.update_layout(
        title="Monthly Income vs Expenses",
        xaxis_title="Month",
        yaxis_title="Amount ($)",
        barmode='group',
        hovermode='x unified'
    )
    
    return fig

def calculate_financial_health_score(transactions, budgets, goals):
    """Calculate a financial health score based on various factors."""
    score = 0
    max_score = 100
    
    # Factor 1: Savings rate (40 points)
    savings_rate = calculate_savings_rate(transactions)
    if savings_rate >= 20:
        score += 40
    elif savings_rate >= 10:
        score += 30
    elif savings_rate >= 5:
        score += 20
    elif savings_rate > 0:
        score += 10
    
    # Factor 2: Budget adherence (30 points)
    if not budgets.empty:
        budget_status = calculate_budget_status(transactions, budgets)
        over_budget = (budget_status['spent'] > budget_status['budget']).sum()
        total_budgets = len(budget_status)
        
        adherence_rate = 1 - (over_budget / total_budgets)
        score += adherence_rate * 30
    
    # Factor 3: Goal progress (30 points)
    if not goals.empty:
        avg_progress = (goals['current'] / goals['target']).mean()
        score += min(avg_progress * 30, 30)
    
    return round(min(score, max_score), 1)

def get_spending_insights(transactions):
    """Generate insights about spending patterns."""
    insights = []
    
    if transactions.empty:
        return ["No transactions available for analysis."]
    
    expense_data = transactions[transactions['type'] == 'Expense']
    
    if not expense_data.empty:
        # Top spending category
        top_category = expense_data.groupby('category')['amount'].sum().idxmax()
        top_amount = expense_data.groupby('category')['amount'].sum().max()
        insights.append(f"Your highest spending category is {top_category} with {format_currency(top_amount)}")
        
        # Average daily spending
        avg_daily = expense_data['amount'].sum() / len(expense_data['date'].unique())
        insights.append(f"Your average daily spending is {format_currency(avg_daily)}")
        
        # Most used payment method
        top_payment = expense_data['payment_method'].mode()
        if not top_payment.empty:
            insights.append(f"You most frequently use {top_payment.iloc[0]} for payments")
    
    income_data = transactions[transactions['type'] == 'Income']
    
    if not income_data.empty:
        # Average income
        avg_income = income_data['amount'].mean()
        insights.append(f"Your average income transaction is {format_currency(avg_income)}")
    
    return insights

def format_date(date):
    """Format a date object to a readable string."""
    return date.strftime('%B %d, %Y')

def calculate_days_until(target_date):
    """Calculate the number of days until a target date."""
    if isinstance(target_date, str):
        target_date = pd.to_datetime(target_date)
    
    today = pd.Timestamp.now()
    delta = (target_date - today).days
    
    return max(delta, 0)

def calculate_required_monthly_savings(current, target, months_remaining):
    """Calculate how much needs to be saved monthly to reach a goal."""
    if months_remaining <= 0:
        return 0
    
    remaining = target - current
    return max(remaining / months_remaining, 0)
