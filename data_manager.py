"""
Data Manager Module
Handles all data operations including transactions, budgets, and financial goals.
Uses CSV files for data persistence.
"""

import pandas as pd
import os
from datetime import datetime

class DataManager:
    def __init__(self, data_dir="data"):
        """Initialize the data manager with a data directory."""
        self.data_dir = data_dir
        self.transactions_file = os.path.join(data_dir, "transactions.csv")
        self.budgets_file = os.path.join(data_dir, "budgets.csv")
        self.goals_file = os.path.join(data_dir, "goals.csv")
        
        # Create data directory if it doesn't exist
        os.makedirs(data_dir, exist_ok=True)
        
        # Initialize data files if they don't exist
        self._initialize_files()
    
    def _initialize_files(self):
        """Create empty data files if they don't exist."""
        # Transactions file
        if not os.path.exists(self.transactions_file):
            df = pd.DataFrame(columns=[
                'date', 'amount', 'category', 'type', 'description', 'payment_method'
            ])
            df.to_csv(self.transactions_file, index=False)
        
        # Budgets file
        if not os.path.exists(self.budgets_file):
            df = pd.DataFrame(columns=['category', 'budget', 'month'])
            df.to_csv(self.budgets_file, index=False)
        
        # Goals file
        if not os.path.exists(self.goals_file):
            df = pd.DataFrame(columns=['name', 'target', 'current', 'target_date'])
            df.to_csv(self.goals_file, index=False)
    
    # ========== TRANSACTION METHODS ==========
    
    def add_transaction(self, date, amount, category, transaction_type, description="", payment_method="Cash"):
        """Add a new transaction to the database."""
        try:
            df = pd.read_csv(self.transactions_file)
            new_transaction = pd.DataFrame([{
                'date': date.strftime('%Y-%m-%d'),
                'amount': amount,
                'category': category,
                'type': transaction_type,
                'description': description,
                'payment_method': payment_method
            }])
            df = pd.concat([df, new_transaction], ignore_index=True)
            df.to_csv(self.transactions_file, index=False)
            return True
        except Exception as e:
            print(f"Error adding transaction: {e}")
            return False
    
    def get_transactions(self, start_date=None, end_date=None):
        """Retrieve transactions within a date range."""
        try:
            df = pd.read_csv(self.transactions_file)
            
            if df.empty:
                return df
            
            df['date'] = pd.to_datetime(df['date'])
            
            if start_date:
                df = df[df['date'] >= pd.to_datetime(start_date)]
            if end_date:
                df = df[df['date'] <= pd.to_datetime(end_date)]
            
            return df.sort_values('date', ascending=False)
        except Exception as e:
            print(f"Error retrieving transactions: {e}")
            return pd.DataFrame()
    
    def delete_transaction(self, index):
        """Delete a transaction by index."""
        try:
            df = pd.read_csv(self.transactions_file)
            df = df.drop(index)
            df.to_csv(self.transactions_file, index=False)
            return True
        except Exception as e:
            print(f"Error deleting transaction: {e}")
            return False
    
    def get_all_transactions(self):
        """Get all transactions without date filtering."""
        try:
            df = pd.read_csv(self.transactions_file)
            if not df.empty:
                df['date'] = pd.to_datetime(df['date'])
            return df
        except Exception as e:
            print(f"Error retrieving all transactions: {e}")
            return pd.DataFrame()
    
    # ========== BUDGET METHODS ==========
    
    def add_budget(self, category, budget_amount, month):
        """Add or update a budget for a specific category and month."""
        try:
            df = pd.read_csv(self.budgets_file)
            month_str = month.strftime('%Y-%m')
            
            # Check if budget already exists for this category and month
            mask = (df['category'] == category) & (df['month'] == month_str)
            
            if mask.any():
                # Update existing budget
                df.loc[mask, 'budget'] = budget_amount
            else:
                # Add new budget
                new_budget = pd.DataFrame([{
                    'category': category,
                    'budget': budget_amount,
                    'month': month_str
                }])
                df = pd.concat([df, new_budget], ignore_index=True)
            
            df.to_csv(self.budgets_file, index=False)
            return True
        except Exception as e:
            print(f"Error adding budget: {e}")
            return False
    
    def get_budgets(self, month=None):
        """Retrieve budgets for a specific month or current month."""
        try:
            df = pd.read_csv(self.budgets_file)
            
            if df.empty:
                return df
            
            if month is None:
                month = datetime.now().replace(day=1)
            
            month_str = month.strftime('%Y-%m')
            df = df[df['month'] == month_str]
            
            return df
        except Exception as e:
            print(f"Error retrieving budgets: {e}")
            return pd.DataFrame()
    
    # ========== FINANCIAL GOALS METHODS ==========
    
    def add_goal(self, name, target_amount, current_amount, target_date):
        """Add a new financial goal."""
        try:
            df = pd.read_csv(self.goals_file)
            
            # Check if goal with same name exists
            if name in df['name'].values:
                return False
            
            new_goal = pd.DataFrame([{
                'name': name,
                'target': target_amount,
                'current': current_amount,
                'target_date': target_date.strftime('%Y-%m-%d')
            }])
            df = pd.concat([df, new_goal], ignore_index=True)
            df.to_csv(self.goals_file, index=False)
            return True
        except Exception as e:
            print(f"Error adding goal: {e}")
            return False
    
    def get_goals(self):
        """Retrieve all financial goals."""
        try:
            df = pd.read_csv(self.goals_file)
            if not df.empty:
                df['target_date'] = pd.to_datetime(df['target_date'])
            return df
        except Exception as e:
            print(f"Error retrieving goals: {e}")
            return pd.DataFrame()
    
    def update_goal(self, name, new_current_amount):
        """Update the current amount for a financial goal."""
        try:
            df = pd.read_csv(self.goals_file)
            df.loc[df['name'] == name, 'current'] = new_current_amount
            df.to_csv(self.goals_file, index=False)
            return True
        except Exception as e:
            print(f"Error updating goal: {e}")
            return False
    
    def delete_goal(self, name):
        """Delete a financial goal by name."""
        try:
            df = pd.read_csv(self.goals_file)
            df = df[df['name'] != name]
            df.to_csv(self.goals_file, index=False)
            return True
        except Exception as e:
            print(f"Error deleting goal: {e}")
            return False
    
    # ========== UTILITY METHODS ==========
    
    def export_data(self, file_path, data_type="transactions"):
        """Export data to Excel or CSV."""
        try:
            if data_type == "transactions":
                df = self.get_all_transactions()
            elif data_type == "budgets":
                df = pd.read_csv(self.budgets_file)
            elif data_type == "goals":
                df = pd.read_csv(self.goals_file)
            else:
                return False
            
            if file_path.endswith('.xlsx'):
                df.to_excel(file_path, index=False)
            else:
                df.to_csv(file_path, index=False)
            
            return True
        except Exception as e:
            print(f"Error exporting data: {e}")
            return False
    
    def get_summary_statistics(self):
        """Get summary statistics for all data."""
        try:
            transactions = self.get_all_transactions()
            
            if transactions.empty:
                return {
                    'total_transactions': 0,
                    'total_income': 0,
                    'total_expenses': 0,
                    'net_balance': 0
                }
            
            total_income = transactions[transactions['type'] == 'Income']['amount'].sum()
            total_expenses = transactions[transactions['type'] == 'Expense']['amount'].sum()
            
            return {
                'total_transactions': len(transactions),
                'total_income': total_income,
                'total_expenses': total_expenses,
                'net_balance': total_income - total_expenses,
                'unique_categories': transactions['category'].nunique(),
                'date_range': f"{transactions['date'].min()} to {transactions['date'].max()}"
            }
        except Exception as e:
            print(f"Error getting summary statistics: {e}")
            return {}
