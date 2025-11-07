# 💰 Personal Finance Tracker

An interactive web application built with Python and Streamlit to help users manage their money, monitor expenses, and achieve financial goals.

## 🎯 Overview

Personal Finance Tracker is designed to address common personal finance challenges such as:
- **Overspending** - Track all expenses and stay within budget
- **High-interest debt accumulation** - Monitor spending patterns and identify savings opportunities
- **Inadequate savings** - Set and track financial goals with actionable insights

## ✨ Features

### 📊 Dashboard
- Real-time financial overview with key metrics
- Visual charts showing expense distribution and spending trends
- Budget status monitoring with progress bars
- Monthly savings rate calculation

### ➕ Transaction Management
- Add income and expense transactions with detailed categorization
- Support for multiple payment methods
- View, filter, and delete transactions
- Date range filtering for easy analysis

### 📝 Budget Planning
- Set monthly budgets by category
- Track spending against budgets with visual indicators
- Alerts for overspending and budget warnings
- Budget vs actual comparison

### 🎯 Financial Goals
- Create custom financial goals (emergency fund, vacation, etc.)
- Track progress toward each goal
- Calculate required monthly savings
- Update goals as you save

### 📈 Reports & Analytics
- Monthly financial summaries
- Category-based spending analysis
- Income vs expenses comparisons
- Spending insights and trends

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/rrobin27/cis150finalprojectexample.git
   cd cis150finalprojectexample
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   streamlit run app.py
   ```

4. **Open in browser**
   - The app will automatically open in your default browser
   - Or navigate to `http://localhost:8501`

## 📁 Project Structure

```
cis150finalprojectexample/
├── app.py                 # Main Streamlit application
├── data_manager.py        # Data handling and persistence
├── utils.py              # Utility functions for charts and calculations
├── requirements.txt      # Python dependencies
├── data/                 # Data storage (auto-created)
│   ├── transactions.csv  # Transaction records
│   ├── budgets.csv       # Budget information
│   └── goals.csv         # Financial goals
└── README.md            # Project documentation
```

## 💡 Usage Guide

### Adding a Transaction
1. Navigate to **Add Transaction** page
2. Select type (Income/Expense)
3. Enter amount, category, date, and description
4. Choose payment method
5. Click "Add Transaction"

### Setting a Budget
1. Go to **Budget Planning** page
2. Click on "Set Budget" tab
3. Select category and enter budget amount
4. Choose month
5. Click "Set Budget"

### Creating a Financial Goal
1. Navigate to **Financial Goals** page
2. Click "Create Goal" tab
3. Enter goal name, target amount, current savings, and target date
4. Click "Create Goal"
5. Track progress and update as you save

### Viewing Reports
1. Go to **Reports** page
2. Select report type (Monthly Summary, Category Analysis, or Income vs Expenses)
3. Choose date range
4. View charts and insights

## 🛠️ Technologies Used

- **[Streamlit](https://streamlit.io/)** - Web application framework
- **[Pandas](https://pandas.pydata.org/)** - Data manipulation and analysis
- **[Plotly](https://plotly.com/)** - Interactive data visualizations
- **CSV files** - Data persistence

## 📊 Data Storage

All data is stored locally in CSV files within the `data/` directory:
- **transactions.csv** - All income and expense records
- **budgets.csv** - Budget allocations by category and month
- **goals.csv** - Financial goals and progress tracking

## 🔒 Privacy & Security

- All data is stored locally on your machine
- No data is sent to external servers
- No account creation or personal information required

## 🤝 Contributing

This is a CIS 150 final project. If you'd like to contribute:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👤 Author

**rrobin27**
- GitHub: [@rrobin27](https://github.com/rrobin27)

## 🙏 Acknowledgments

- Built as a final project for CIS 150
- Inspired by the need for accessible personal finance management tools
- Thanks to the Streamlit community for excellent documentation

## 📞 Support

If you encounter any issues or have questions:
1. Check existing issues on GitHub
2. Create a new issue with a detailed description
3. Include screenshots if relevant

## ☁️ Deployment to Streamlit Community Cloud

### Prerequisites
- GitHub account
- Your code pushed to a GitHub repository

### Step-by-Step Deployment

1. **Push your code to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit"
   git push origin main
   ```

2. **Go to Streamlit Community Cloud**
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Sign in with your GitHub account

3. **Deploy your app**
   - Click "New app"
   - Select your repository: `rrobin27/cis150finalprojectexample`
   - Set branch: `main`
   - Set main file path: `app.py`
   - Click "Deploy!"

4. **Wait for deployment**
   - Streamlit will install dependencies from `requirements.txt`
   - Your app will be live in 2-3 minutes
   - You'll get a URL like: `https://yourapp.streamlit.app`

### Configuration Files

The following files are included for deployment:
- `.streamlit/config.toml` - App theme and server configuration
- `.gitignore` - Files to exclude from Git
- `requirements.txt` - Python dependencies

### Important Notes

- **Data Persistence**: CSV files in the `data/` directory will reset on each deployment. For production, consider using:
  - Streamlit Secrets for configuration
  - External database (PostgreSQL, MongoDB)
  - Cloud storage (AWS S3, Google Cloud Storage)

- **Free Tier Limits**: Streamlit Community Cloud free tier includes:
  - 1 GB of memory
  - 1 CPU core
  - Apps sleep after inactivity (wake up automatically when accessed)

### Sharing Your App

Once deployed, share your app URL with:
- Friends and family for personal finance tracking
- Classmates for project demonstration
- On your portfolio or resume

### Updating Your Deployed App

After making changes locally:
```bash
git add .
git commit -m "Description of changes"
git push origin main
```

Streamlit will automatically redeploy your app within minutes!

## 🚧 Future Enhancements

Potential features for future development:
- Data export to Excel/PDF
- Multiple user accounts
- Expense prediction using ML
- Mobile-responsive design improvements
- Cloud storage integration
- Receipt scanning and OCR
- Recurring transactions support
- Multi-currency support
- Database integration for persistent storage

---

**Happy budgeting! 💰**
