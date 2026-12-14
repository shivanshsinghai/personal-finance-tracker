# 💰 Personal Finance Calculator

A simple command-line Python program that takes your income, expenses and savings goal, then prints a complete financial summary — monthly, weekly, daily and annual — along with how much you need to save each month to hit your target.

**Author:** Shivansh Singh ([@shivanshsinghai](https://github.com/shivanshsinghai))

---

## ✨ Features

- Collects income details: salary, annual bonus and side income
- Collects monthly expenses: rent, food, transport, utilities and entertainment
- Calculates total monthly income, expenses and savings
- Shows savings rate, expense ratio and rent/food percentages
- Plans your savings goal: gap, required monthly saving and time frame
- Breaks income and expenses down into weekly and daily views
- Gives an annual overview of income, expenses and savings potential

---

## 📋 Requirements

- **Python 3.8 or higher**
- No external libraries needed (uses only the Python standard library)

Check your Python version:

```bash
python --version
```

---

## 🚀 Installation

### 1. Clone the repository

```bash
git clone https://github.com/shivanshsinghai/personal-finance-calculator.git
cd personal-finance-calculator
```

### 2. (Optional) Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Run the program

```bash
python app.py
```

> Replace `personal_finance_calculator.py` with your actual file name. On macOS/Linux you may need `python3` instead of `python`.

---

## 📖 User Guide

When you run the program, it asks for your details in three sections. Enter **numbers only** (no currency symbols or commas) for every amount.

### Step 1 — Personal & Income Details

| Prompt | What to enter | Example |
|---|---|---|
| Full name | Your name | `Shivansh Singh` |
| Monthly salary | Take-home salary per month | `50000` |
| Annual bonus | Total bonus per year | `60000` |
| Monthly side income | Freelance or other monthly income | `5000` |

### Step 2 — Monthly Expense Details

| Prompt | What to enter | Example |
|---|---|---|
| Monthly rent | Rent per month | `15000` |
| Monthly food budget | Groceries and eating out | `8000` |
| Monthly transport cost | Commute and fuel | `3000` |
| Monthly utilities | Electricity, water, internet, phone | `2500` |
| Monthly entertainment budget | Movies, subscriptions, outings | `2000` |

### Step 3 — Savings Goal Details

| Prompt | What to enter | Example |
|---|---|---|
| Current savings | What you have saved so far | `100000` |
| Target savings | The amount you want to reach | `500000` |
| Number of months | Months in which you want to reach it | `24` |

### Understanding the Output

The report is split into these sections:

| Section | What it tells you |
|---|---|
| **Income Breakdown** | Salary, monthly share of bonus (annual bonus ÷ 12), side income and total income |
| **Expense Breakdown** | Each expense category and total monthly expenses |
| **Savings & Analysis** | Monthly savings, savings rate, expense ratio, annual savings potential, rent and food share of spending |
| **Savings Goal Planning** | Gap between current and target savings, and the monthly amount needed to reach the goal in your chosen time |
| **Weekly & Daily View** | Income and expenses averaged per week and per day |
| **Annual Overview** | Yearly income, expenses and savings |

### Key Formulas

```
Monthly Bonus            = Annual Bonus / 12
Total Monthly Income     = Salary + Monthly Bonus + Side Income
Total Monthly Expenses   = Rent + Food + Transport + Utilities + Entertainment
Monthly Savings          = Total Monthly Income - Total Monthly Expenses
Expense Ratio            = (Monthly Expenses / Monthly Income) x 100
Savings Gap              = Target Savings - Current Savings
Required Monthly Saving  = Savings Gap / Number of Months
```

### Sample Run

```
==================================================
Personal Finance Calculator
==================================================

--- PERSONAL & INCOME DETAILS ---
enter your full name:Shivansh Singh
enter your monthly salary:50000
enter your annual bonus:60000
enter your monthly side income:5000
...
```

---

## ⚠️ Notes & Known Limitations

- Inputs are read with `eval()`, which is convenient but unsafe for untrusted input. Only type plain numbers. Switching to `float(input(...))` is recommended.
- Entering `0` for expenses or number of months will cause a division-by-zero error.
- Amounts are printed as plain numbers with no currency formatting.
- The report is shown in the terminal only and is not saved to a file.

---

## 🛣️ Roadmap

- [ ] Replace `eval()` with validated `float()` input
- [ ] Add input validation and friendly error messages
- [ ] Format output with currency symbols and 2 decimal places
- [ ] Export the report to a text or CSV file
- [ ] Add a simple GUI or web interface

---

## 🤝 Contributing

Suggestions and improvements are welcome.

1. Fork the repository
2. Create a branch: `git checkout -b feature/your-feature`
3. Commit your changes: `git commit -m "Add your feature"`
4. Push the branch: `git push origin feature/your-feature`
5. Open a Pull Request

---

## 👤 Author

**Shivansh Singh**
GitHub: [@shivanshsinghai](https://github.com/shivanshsinghai)
