# Copilot Instructions - Personal Finance Tracker

## Project Architecture

This is a **Streamlit-based personal finance tracker** with a three-layer architecture:
- **`app.py`** - Main UI layer with 6 pages: Dashboard, Add Transaction, View Transactions, Budget Planning, Financial Goals, and Reports
- **`data_manager.py`** - Data persistence layer using CSV files (transactions, budgets, goals)
- **`utils.py`** - Visualization and calculation utilities (Plotly charts, financial metrics)

All data is stored locally in `data/` directory as CSV files for simplicity and portability.

## Key Design Patterns

### Data Flow
1. User interacts with Streamlit UI (`app.py`)
2. DataManager singleton (`@st.cache_resource`) handles all CRUD operations
3. Data persists to CSV files in `data/` directory
4. Utility functions generate visualizations from raw data

### State Management
- Streamlit's session state is minimized; data is read from CSV on each interaction
- `st.rerun()` refreshes UI after data changes (add/delete/update operations)
- DataManager is cached as a resource to maintain single instance

### Categories & Types
- **Transaction types**: `Income` or `Expense` (string literals, case-sensitive)
- **Default categories**: "Food & Dining", "Transportation", "Shopping", "Entertainment", "Bills & Utilities", "Healthcare", "Education", "Salary", "Freelance", "Investment", "Other"
- **Payment methods**: "Cash", "Credit Card", "Debit Card", "Bank Transfer", "Digital Wallet"

## Common Development Workflows

### Running the Application
```bash
streamlit run app.py
```
App opens at `http://localhost:8501`

### Adding a New Feature
1. If UI changes: Edit relevant page section in `app.py`
2. If data operations: Add method to `DataManager` class in `data_manager.py`
3. If visualization: Add function to `utils.py` using Plotly
4. Test by running app and navigating to the modified page

### Data File Structure
- `transactions.csv`: date, amount, category, type, description, payment_method
- `budgets.csv`: category, budget, month (format: YYYY-MM)
- `goals.csv`: name, target, current, target_date

## Important Conventions

### Date Handling
- Store dates as strings in `YYYY-MM-DD` format
- Convert with `pd.to_datetime()` for calculations
- Month budgets use `YYYY-MM` format (day always = 1)

### Currency Formatting
Always use `format_currency()` from `utils.py` for displaying money:
```python
format_currency(1234.56)  # Returns "$1,234.56"
```

### Chart Creation Pattern
All Plotly charts follow this pattern:
```python
def create_chart_name(data):
    """Create a specific chart."""
    # Process data
    fig = px.chart_type(...)  # or go.Figure()
    fig.update_layout(title="...", xaxis_title="...", yaxis_title="...")
    return fig
```

### Form Submissions
Use Streamlit forms for multi-field inputs:
```python
with st.form("form_name"):
    field1 = st.input_widget(...)
    submitted = st.form_submit_button("Submit")
    if submitted:
        dm.add_data(...)
        st.success("Success message")
```

## Gotchas & Common Issues

### Empty DataFrame Handling
Always check if DataFrames are empty before operations:
```python
if not transactions.empty:
    # Process data
else:
    st.info("No data available")
```

### Budget Month Matching
Current month budgets use:
```python
month = datetime.now().replace(day=1)
```
This ensures consistent month comparison (always 1st of month).

### Streamlit Caching
DataManager uses `@st.cache_resource` - changes to CSV files are reflected immediately because we read from disk each time, not from cache.

## Testing Approach

Manual testing workflow:
1. **Add sample data** - Create transactions across multiple categories and dates
2. **Set budgets** - Verify budget tracking and alerts work
3. **Create goals** - Test goal progress calculations
4. **Check visualizations** - Ensure charts render with sample data
5. **Test edge cases** - Empty data, zero amounts, past dates

## Dependencies

Key libraries (see `requirements.txt`):
- `streamlit` - Web framework
- `pandas` - Data manipulation
- `plotly` - Interactive charts
- `openpyxl` - Excel export support

## File Organization

```
app.py              # 500+ lines, 6 page sections (Dashboard, Add Transaction, etc.)
data_manager.py     # DataManager class with CRUD methods for 3 entity types
utils.py            # 15+ utility functions for charts, calculations, formatting
data/               # Auto-created directory for CSV storage
```

## When Adding New Features

### New Transaction Category
Update category lists in:
1. `app.py` - "Add Transaction" page selectbox
2. `app.py` - "Budget Planning" page selectbox

### New Visualization
1. Create function in `utils.py` that returns Plotly figure
2. Call from appropriate page in `app.py` using `st.plotly_chart(fig, use_container_width=True)`

### New Data Entity
1. Add CSV file initialization in `DataManager._initialize_files()`
2. Add CRUD methods to `DataManager` class
3. Create UI in `app.py` for user interaction

## AI Agent Guidelines

- **Preserve existing data structures** - CSV columns are referenced throughout codebase
- **Match visual styling** - Use existing CSS classes (`.metric-card`, `.success-box`, etc.)
- **Follow Streamlit patterns** - Use columns, expanders, forms, and metrics consistently
- **Test data operations** - Always verify CSV files are correctly read/written
- **Keep pages focused** - Each navigation page should handle one primary function
