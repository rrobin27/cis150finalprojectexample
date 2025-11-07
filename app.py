"""
Personal Finance Tracker - Main Application
A Streamlit web application for managing personal finances, tracking expenses, and achieving financial goals.
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import plotly.express as px
import plotly.graph_objects as go
from data_manager import DataManager
from utils import create_expense_pie_chart, create_spending_trend, calculate_budget_status, format_currency

# Page configuration
st.set_page_config(
    page_title="Personal Finance Tracker",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize data manager
@st.cache_resource
def get_data_manager():
    return DataManager()

dm = get_data_manager()

# Custom CSS for better styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #1f77b4;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 4px solid #28a745;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 4px solid #ffc107;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .danger-box {
        background-color: #f8d7da;
        border-left: 4px solid #dc3545;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar navigation
st.sidebar.title("💰 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Dashboard", "Add Transaction", "View Transactions", "Budget Planning", "Financial Goals", "Reports"]
)

# ========== DASHBOARD PAGE ==========
if page == "Dashboard":
    st.markdown('<p class="main-header">📊 Financial Dashboard</p>', unsafe_allow_html=True)
    
    # Date range filter
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("From", datetime.now() - timedelta(days=30))
    with col2:
        end_date = st.date_input("To", datetime.now())
    
    # Get filtered transactions
    transactions = dm.get_transactions(start_date, end_date)
    
    if not transactions.empty:
        # Calculate metrics
        total_income = transactions[transactions['type'] == 'Income']['amount'].sum()
        total_expenses = transactions[transactions['type'] == 'Expense']['amount'].sum()
        net_balance = total_income - total_expenses
        
        # Display metrics
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("💵 Total Income", format_currency(total_income))
        with col2:
            st.metric("💸 Total Expenses", format_currency(total_expenses))
        with col3:
            st.metric("💰 Net Balance", format_currency(net_balance), 
                     delta=format_currency(net_balance))
        with col4:
            savings_rate = (net_balance / total_income * 100) if total_income > 0 else 0
            st.metric("📈 Savings Rate", f"{savings_rate:.1f}%")
        
        st.markdown("---")
        
        # Charts
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("Expenses by Category")
            expense_data = transactions[transactions['type'] == 'Expense']
            if not expense_data.empty:
                fig = create_expense_pie_chart(expense_data)
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No expenses to display")
        
        with col2:
            st.subheader("Spending Trend")
            fig = create_spending_trend(transactions)
            st.plotly_chart(fig, use_container_width=True)
        
        # Budget status
        st.markdown("---")
        st.subheader("📊 Budget Status")
        budgets = dm.get_budgets()
        if not budgets.empty:
            budget_status = calculate_budget_status(transactions, budgets)
            for _, budget in budget_status.iterrows():
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.write(f"**{budget['category']}**")
                    progress = min(budget['spent'] / budget['budget'], 1.0) if budget['budget'] > 0 else 0
                    st.progress(progress)
                with col2:
                    st.write(f"Spent: {format_currency(budget['spent'])}")
                with col3:
                    remaining = budget['budget'] - budget['spent']
                    color = "normal" if remaining >= 0 else "inverse"
                    st.write(f"Left: {format_currency(remaining)}")
        else:
            st.info("No budgets set. Go to Budget Planning to create one.")
    else:
        st.info("No transactions found for the selected date range.")

# ========== ADD TRANSACTION PAGE ==========
elif page == "Add Transaction":
    st.markdown('<p class="main-header">➕ Add Transaction</p>', unsafe_allow_html=True)
    
    with st.form("transaction_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            transaction_type = st.selectbox("Type", ["Expense", "Income"])
            amount = st.number_input("Amount ($)", min_value=0.01, step=0.01)
            category = st.selectbox(
                "Category",
                ["Food & Dining", "Transportation", "Shopping", "Entertainment", 
                 "Bills & Utilities", "Healthcare", "Education", "Salary", 
                 "Freelance", "Investment", "Other"]
            )
        
        with col2:
            date = st.date_input("Date", datetime.now())
            description = st.text_input("Description")
            payment_method = st.selectbox(
                "Payment Method",
                ["Cash", "Credit Card", "Debit Card", "Bank Transfer", "Digital Wallet"]
            )
        
        submitted = st.form_submit_button("Add Transaction", use_container_width=True)
        
        if submitted:
            dm.add_transaction(
                date=date,
                amount=amount,
                category=category,
                transaction_type=transaction_type,
                description=description,
                payment_method=payment_method
            )
            st.success(f"✅ {transaction_type} of {format_currency(amount)} added successfully!")
            st.balloons()

# ========== VIEW TRANSACTIONS PAGE ==========
elif page == "View Transactions":
    st.markdown('<p class="main-header">📋 View Transactions</p>', unsafe_allow_html=True)
    
    # Filters
    col1, col2, col3 = st.columns(3)
    with col1:
        filter_type = st.selectbox("Filter by Type", ["All", "Income", "Expense"])
    with col2:
        start_date = st.date_input("From", datetime.now() - timedelta(days=30))
    with col3:
        end_date = st.date_input("To", datetime.now())
    
    transactions = dm.get_transactions(start_date, end_date)
    
    if filter_type != "All":
        transactions = transactions[transactions['type'] == filter_type]
    
    if not transactions.empty:
        st.write(f"**Total Transactions:** {len(transactions)}")
        
        # Display transactions table
        display_df = transactions[['date', 'type', 'category', 'amount', 'description', 'payment_method']].copy()
        display_df['amount'] = display_df['amount'].apply(format_currency)
        display_df['date'] = pd.to_datetime(display_df['date']).dt.strftime('%Y-%m-%d')
        
        st.dataframe(display_df, use_container_width=True, hide_index=True)
        
        # Delete transaction
        st.markdown("---")
        st.subheader("Delete Transaction")
        transaction_ids = transactions.index.tolist()
        if transaction_ids:
            delete_id = st.selectbox("Select transaction to delete", transaction_ids)
            if st.button("Delete Transaction"):
                dm.delete_transaction(delete_id)
                st.success("Transaction deleted successfully!")
                st.rerun()
    else:
        st.info("No transactions found.")

# ========== BUDGET PLANNING PAGE ==========
elif page == "Budget Planning":
    st.markdown('<p class="main-header">📝 Budget Planning</p>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Set Budget", "View Budgets"])
    
    with tab1:
        st.subheader("Create Monthly Budget")
        with st.form("budget_form"):
            category = st.selectbox(
                "Category",
                ["Food & Dining", "Transportation", "Shopping", "Entertainment", 
                 "Bills & Utilities", "Healthcare", "Education", "Other"]
            )
            budget_amount = st.number_input("Budget Amount ($)", min_value=0.01, step=10.0)
            month = st.date_input("Month", datetime.now()).replace(day=1)
            
            submitted = st.form_submit_button("Set Budget", use_container_width=True)
            
            if submitted:
                dm.add_budget(category, budget_amount, month)
                st.success(f"✅ Budget of {format_currency(budget_amount)} set for {category}!")
    
    with tab2:
        st.subheader("Current Budgets")
        budgets = dm.get_budgets()
        
        if not budgets.empty:
            # Get current month transactions
            current_month = datetime.now().replace(day=1)
            next_month = (current_month + timedelta(days=32)).replace(day=1)
            transactions = dm.get_transactions(current_month, next_month)
            
            budget_status = calculate_budget_status(transactions, budgets)
            
            for _, budget in budget_status.iterrows():
                st.markdown(f"### {budget['category']}")
                
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Budget", format_currency(budget['budget']))
                with col2:
                    st.metric("Spent", format_currency(budget['spent']))
                with col3:
                    remaining = budget['budget'] - budget['spent']
                    st.metric("Remaining", format_currency(remaining))
                
                progress = min(budget['spent'] / budget['budget'], 1.0) if budget['budget'] > 0 else 0
                st.progress(progress)
                
                if progress > 1.0:
                    st.markdown(f'<div class="danger-box">⚠️ Over budget by {format_currency(budget["spent"] - budget["budget"])}!</div>', unsafe_allow_html=True)
                elif progress > 0.8:
                    st.markdown(f'<div class="warning-box">⚠️ Warning: {progress*100:.0f}% of budget used</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div class="success-box">✅ On track: {progress*100:.0f}% of budget used</div>', unsafe_allow_html=True)
                
                st.markdown("---")
        else:
            st.info("No budgets set yet.")

# ========== FINANCIAL GOALS PAGE ==========
elif page == "Financial Goals":
    st.markdown('<p class="main-header">🎯 Financial Goals</p>', unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["Create Goal", "Track Goals"])
    
    with tab1:
        st.subheader("Set a New Financial Goal")
        with st.form("goal_form"):
            goal_name = st.text_input("Goal Name", placeholder="e.g., Emergency Fund, Vacation")
            target_amount = st.number_input("Target Amount ($)", min_value=0.01, step=100.0)
            current_amount = st.number_input("Current Saved ($)", min_value=0.0, step=10.0)
            target_date = st.date_input("Target Date", datetime.now() + timedelta(days=365))
            
            submitted = st.form_submit_button("Create Goal", use_container_width=True)
            
            if submitted:
                dm.add_goal(goal_name, target_amount, current_amount, target_date)
                st.success(f"✅ Goal '{goal_name}' created successfully!")
    
    with tab2:
        st.subheader("Your Financial Goals")
        goals = dm.get_goals()
        
        if not goals.empty:
            for _, goal in goals.iterrows():
                st.markdown(f"### {goal['name']}")
                
                progress = goal['current'] / goal['target'] if goal['target'] > 0 else 0
                
                col1, col2, col3, col4 = st.columns(4)
                with col1:
                    st.metric("Target", format_currency(goal['target']))
                with col2:
                    st.metric("Saved", format_currency(goal['current']))
                with col3:
                    remaining = goal['target'] - goal['current']
                    st.metric("Remaining", format_currency(remaining))
                with col4:
                    days_left = (pd.to_datetime(goal['target_date']) - pd.Timestamp.now()).days
                    st.metric("Days Left", f"{days_left} days")
                
                st.progress(min(progress, 1.0))
                st.write(f"**Progress:** {progress*100:.1f}%")
                
                if progress >= 1.0:
                    st.markdown(f'<div class="success-box">🎉 Goal achieved!</div>', unsafe_allow_html=True)
                else:
                    monthly_savings = remaining / max(days_left / 30, 1)
                    st.info(f"💡 Save {format_currency(monthly_savings)}/month to reach your goal")
                
                # Update goal
                with st.expander("Update Goal"):
                    new_amount = st.number_input(f"Add to savings", min_value=0.0, step=10.0, key=f"update_{goal.name}")
                    if st.button(f"Update", key=f"btn_{goal.name}"):
                        dm.update_goal(goal.name, goal['current'] + new_amount)
                        st.success("Goal updated!")
                        st.rerun()
                
                st.markdown("---")
        else:
            st.info("No financial goals set yet.")

# ========== REPORTS PAGE ==========
elif page == "Reports":
    st.markdown('<p class="main-header">📊 Financial Reports</p>', unsafe_allow_html=True)
    
    report_type = st.selectbox("Select Report", ["Monthly Summary", "Category Analysis", "Income vs Expenses"])
    
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("From", datetime.now() - timedelta(days=90))
    with col2:
        end_date = st.date_input("To", datetime.now())
    
    transactions = dm.get_transactions(start_date, end_date)
    
    if not transactions.empty:
        if report_type == "Monthly Summary":
            st.subheader("📅 Monthly Summary")
            
            transactions['month'] = pd.to_datetime(transactions['date']).dt.to_period('M')
            monthly_summary = transactions.groupby(['month', 'type'])['amount'].sum().unstack(fill_value=0)
            
            if 'Income' not in monthly_summary.columns:
                monthly_summary['Income'] = 0
            if 'Expense' not in monthly_summary.columns:
                monthly_summary['Expense'] = 0
            
            monthly_summary['Net'] = monthly_summary['Income'] - monthly_summary['Expense']
            
            st.dataframe(monthly_summary.style.format(format_currency), use_container_width=True)
            
            # Chart
            fig = go.Figure()
            fig.add_trace(go.Bar(x=monthly_summary.index.astype(str), y=monthly_summary['Income'], name='Income'))
            fig.add_trace(go.Bar(x=monthly_summary.index.astype(str), y=monthly_summary['Expense'], name='Expenses'))
            fig.update_layout(title="Monthly Income vs Expenses", barmode='group')
            st.plotly_chart(fig, use_container_width=True)
        
        elif report_type == "Category Analysis":
            st.subheader("📊 Category Breakdown")
            
            category_summary = transactions.groupby(['category', 'type'])['amount'].sum().unstack(fill_value=0)
            st.dataframe(category_summary.style.format(format_currency), use_container_width=True)
            
            # Top spending categories
            expense_by_category = transactions[transactions['type'] == 'Expense'].groupby('category')['amount'].sum().sort_values(ascending=False)
            
            fig = px.bar(
                x=expense_by_category.values,
                y=expense_by_category.index,
                orientation='h',
                title="Top Spending Categories",
                labels={'x': 'Amount ($)', 'y': 'Category'}
            )
            st.plotly_chart(fig, use_container_width=True)
        
        elif report_type == "Income vs Expenses":
            st.subheader("💰 Income vs Expenses Analysis")
            
            income = transactions[transactions['type'] == 'Income']['amount'].sum()
            expenses = transactions[transactions['type'] == 'Expense']['amount'].sum()
            
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total Income", format_currency(income))
            with col2:
                st.metric("Total Expenses", format_currency(expenses))
            with col3:
                st.metric("Net Savings", format_currency(income - expenses))
            
            # Pie chart
            fig = go.Figure(data=[go.Pie(
                labels=['Income', 'Expenses'],
                values=[income, expenses],
                hole=.3
            )])
            fig.update_layout(title="Income vs Expenses Distribution")
            st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No transactions found for the selected date range.")

# Footer
st.markdown("---")
st.markdown(
    """
    <div style='text-align: center; color: gray;'>
    <p>Personal Finance Tracker | Built with Streamlit 💰</p>
    </div>
    """,
    unsafe_allow_html=True
)
