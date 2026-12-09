# SpendWise – Smart Expense Analyzer

> **A personal finance management application that converts raw transaction data into intelligent spending insights.**

[![Python](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://python.org)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.37+-red.svg)](https://streamlit.io)
[![Pandas](https://img.shields.io/badge/Pandas-2.2+-green.svg)](https://pandas.pydata.org)
[![Plotly](https://img.shields.io/badge/Plotly-5.22+-orange.svg)](https://plotly.com)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 📖 Table of Contents

- [Project Overview](#-project-overview)
- [Unique Selling Proposition](#-unique-selling-proposition)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Installation](#-installation)
- [Usage](#-usage)
- [Project Structure](#-project-structure)
- [Product Documentation](#-product-documentation)
  - [Problem Statement](#-problem-statement)
  - [Target Users](#-target-users)
  - [User Stories](#-user-stories)
  - [Product Requirements Document (PRD)](#-product-requirements-document-prd)
  - [Feature Prioritization (MoSCoW)](#-feature-prioritization-moscow)
  - [Product Metrics](#-product-metrics)
- [Screenshots](#-screenshots)
- [Demo Data](#-demo-data)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Project Overview

**SpendWise** is a web-based personal finance application built with Python and Streamlit that helps users track expenses, analyze spending behavior, identify unusual transactions, and receive intelligent spending insights.

### The Problem

People often track expenses manually or use basic expense trackers that only display transaction histories. They struggle to:
- Understand where their money actually goes
- Identify which categories consume the most money
- See how spending changes over time
- Spot unusually large transactions
- Find areas to reduce unnecessary expenses

### The Solution

SpendWise converts raw transaction data into **understandable financial insights** through:
- 📊 **Interactive Dashboard** with key financial metrics
- 🧠 **Smart Spending Insights** powered by statistical analysis
- 🔍 **Unusual Expense Detection** using Z-score anomaly detection
- 📈 **Month-over-Month Comparison** with trend analysis
- 💡 **Actionable Saving Suggestions** based on actual data

---

## 🌟 Unique Selling Proposition

**Smart Spending Insights – Explain where the user's money is going and identify unusual spending patterns.**

Unlike basic expense trackers, SpendWise provides:

### A. Unusual Expense Detection
- Category-wise statistical analysis (mean, standard deviation, Z-score)
- Configurable anomaly threshold (default: 2.5 standard deviations)
- **Human-readable explanations** instead of raw anomaly scores
- Example: *"This Shopping expense of ₹8,000 is 3.2 standard deviations above the category average (₹2,000). Typical range: ₹0 – ₹6,000."*

### B. Monthly Spending Comparison
- Current month vs previous month by category
- Absolute difference and percentage change
- Handles zero previous-month spending gracefully
- Visual trend indicators (📈 Increased, 📉 Decreased, 🆕 New)

### C. Spending Pattern Analysis
- Highest/lowest spending categories
- Average daily spending
- Total monthly expenses
- Most expensive transaction
- Transaction count and frequency

### D. Smart Saving Suggestions
Rule-based logic generating suggestions from actual calculated data:
- *"Shopping is your highest spending category (42% of total). Consider setting a monthly budget."*
- *"Your food expenses increased 25% vs last month (₹8,000 → ₹10,000)."*
- *"You have 3 unusually large transactions this month. Review for intentionality."*

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **📊 Dashboard** | Total expenses, current month spending, avg daily spending, top category, transaction count with metric cards |
| **💳 Transaction Management** | View, add, delete transactions; filter by category/date/search; persistent CSV storage |
| **📈 Expense Analytics** | Category pie chart, monthly bar chart, daily line chart, payment method distribution |
| **🧠 Smart Insights** | Anomaly detection, MoM comparison, spending patterns, savings suggestions |
| **📁 CSV Upload** | Upload custom CSV with validation; switch between demo/uploaded data |
| **🎨 Professional UI** | Light theme, navy sidebar, green/red indicators, rounded cards, responsive Plotly charts |

---

## 🛠️ Technology Stack

| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.10+ | Core application logic |
| Streamlit | 1.37+ | Web application framework |
| Pandas | 2.2+ | Data processing & analysis |
| NumPy | 1.26+ | Statistical calculations |
| Plotly | 5.22+ | Interactive visualizations |
| CSV | Built-in | Local data storage |

---

## 🚀 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Step-by-Step Setup

```bash
# 1. Clone or navigate to the project directory
cd SpendWise

# 2. Create virtual environment
python -m venv .venv

# 3. Activate virtual environment
# Windows:
.venv\Scripts\activate
# Mac/Linux:
source .venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Generate demo dataset (synthetic data)
python generate_data.py

# 6. Launch the application
streamlit run main.py
```

The application will open at `http://localhost:8501`

### Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError` | Ensure virtual environment is activated and `pip install -r requirements.txt` completed |
| `streamlit: command not found` | Re-activate virtual environment; reinstall with `pip install streamlit` |
| Port 8501 in use | Run `streamlit run main.py --server.port 8502` |
| CSV encoding errors | Ensure CSV is UTF-8 encoded; use `encoding='utf-8'` in pandas read_csv |

---

## 📖 Usage

### Running with Demo Data
1. Run `python generate_data.py` to create `expenses.csv` with 1,000 synthetic transactions
2. Launch with `streamlit run main.py`
3. Explore all features with realistic Indian expense data

### Using Your Own Data
1. Prepare a CSV with these columns:
   - `Transaction_ID`, `Date`, `Category`, `Description`, `Amount`, `Payment_Method`, `Transaction_Type`
2. In the sidebar, click **"Upload Your Expense CSV"**
3. The app validates and cleans your data automatically
4. Switch between demo and your data using the sidebar button

### Valid Categories
`Food`, `Shopping`, `Transport`, `Entertainment`, `Healthcare`, `Bills`, `Education`, `Others`

### Valid Payment Methods
`UPI`, `Credit Card`, `Debit Card`, `Cash`, `Net Banking`

### Valid Transaction Types
`Debit` (expenses), `Credit` (income/refunds)

---

## 📁 Project Structure

```
SpendWise/
│
├── main.py                 # Streamlit web application
├── generate_data.py        # Synthetic data generator (1,000 transactions)
├── analytics.py            # Core analytics & insight functions
├── expenses.csv            # Generated demo dataset
├── requirements.txt        # Python dependencies
├── README.md              # This file
│
├── assets/
│   └── logo.png           # Application logo
│
└── screenshots/           # Application screenshots
    ├── dashboard.png
    ├── transactions.png
    ├── analytics.png
    └── insights.png
```

---

## 📋 Product Documentation

### A. Problem Statement

**Customers struggle to understand their financial behavior from raw transaction data.**

Traditional expense trackers act as digital ledgers—recording transactions but failing to answer:
- *"Where did my money go this month?"*
- *"Is this ₹5,000 shopping expense normal for me?"*
- *"Am I spending more on food than last month?"*
- *"Where can I actually save money?"*

This creates a gap between **data collection** and **actionable insight**, leading to poor financial decisions and missed savings opportunities.

### B. Target Users

| Persona | Description | Pain Points | Goals |
|---------|-------------|-------------|-------|
| **College Student** (Priya, 21) | Limited income, irregular expenses, learning budgeting | Doesn't know where money goes; surprised by end-of-month balance | Track spending by category; identify unnecessary expenses; build saving habit |
| **Young Professional** (Rahul, 27) | Stable income, lifestyle inflation, multiple payment methods | Hard to track across UPI/cards; misses unusual charges; no time for manual analysis | Automated insights; anomaly alerts; monthly trend comparison |
| **Budget-Conscious Family** (Sharmas, 35+) | Fixed income, recurring bills, variable expenses | Overspending in certain categories; hard to compare months; need actionable advice | Category budgets; MoM comparison; savings suggestions |

### C. User Stories

| ID | User Story | Acceptance Criteria |
|----|------------|---------------------|
| US-01 | As a user, I want to categorize my expenses so that I can understand where my money goes. | Categories displayed in dashboard; pie chart shows breakdown; filter by category works |
| US-02 | As a user, I want to identify unusual transactions so that I can review unexpected spending. | Anomaly detection with Z-score > 2.5; explanations in plain language; severity indicators |
| US-03 | As a user, I want to compare monthly expenses so that I can understand changes in my spending behavior. | MoM comparison table; percentage changes; visual trend indicators |
| US-04 | As a user, I want to add/delete transactions so that my data stays accurate. | Form with validation; immediate persistence to CSV; delete confirmation |
| US-05 | As a user, I want to upload my own CSV so that I can analyze my real bank data. | CSV upload with column validation; error messages for invalid data; switch between data sources |
| US-06 | As a user, I want to see daily spending patterns so that I can identify high-spend days. | Line chart of daily expenses; hover for details; date range filter |
| US-07 | As a user, I want smart saving suggestions so that I can reduce unnecessary expenses. | Rule-based suggestions from actual data; prioritized by severity; actionable advice |

### D. Product Requirements Document (PRD)

#### Problem Statement
Users cannot derive actionable insights from raw expense data, leading to unconscious overspending and missed savings opportunities.

#### Objectives
1. **Primary**: Convert transaction data into understandable financial insights
2. **Secondary**: Provide professional-grade analytics accessible to non-technical users
3. **Tertiary**: Demonstrate product thinking, data analysis, and full-stack development skills

#### Target Audience
- Primary: Young professionals (22-35) managing personal finances
- Secondary: College students learning budgeting
- Tertiary: Anyone wanting to understand spending patterns

#### Functional Requirements

| ID | Requirement | Priority |
|----|-------------|----------|
| FR-01 | Load and display expense data from CSV | Must Have |
| FR-02 | Generate synthetic demo data (1,000 transactions, 6 months) | Must Have |
| FR-03 | Dashboard with 5+ key metrics (total, monthly, daily avg, top category, count) | Must Have |
| FR-04 | Interactive visualizations (pie, bar, line, donut charts) | Must Have |
| FR-05 | Transaction CRUD (Create, Read, Delete) with validation | Must Have |
| FR-06 | Filter by date range, category, payment method, search text | Must Have |
| FR-07 | Category-wise expense analysis with statistics | Must Have |
| FR-08 | Month-over-month comparison with % change | Must Have |
| FR-09 | Z-score based anomaly detection (configurable threshold) | Must Have |
| FR-10 | Human-readable anomaly explanations | Must Have |
| FR-11 | Rule-based smart saving suggestions | Must Have |
| FR-12 | CSV upload with validation and error handling | Must Have |
| FR-13 | Switch between demo and uploaded data | Must Have |
| FR-14 | Professional FinTech UI (light theme, navy sidebar, metric cards) | Must Have |

#### Non-Functional Requirements

| ID | Requirement |
|----|-------------|
| NFR-01 | Application loads in <3 seconds |
| NFR-02 | All charts interactive (hover, zoom, pan) |
| NFR-03 | Data persists across sessions via CSV |
| NFR-04 | Handles 10,000+ transactions without lag |
| NFR-05 | Graceful error handling for invalid inputs |
| NFR-06 | Responsive layout (works on 1366×768+) |
| NFR-07 | No external API dependencies |
| NFR-08 | Runs locally without database setup |

#### MVP Scope
✅ All Must Have functional requirements  
✅ Core analytics (category, monthly, daily, payment method)  
✅ Anomaly detection with explanations  
✅ Smart insights generation  
✅ CSV upload/validation  
✅ Professional UI  

#### Out of Scope (Future Enhancements)
- User authentication & multi-user support
- Bank API integration (auto-fetch transactions)
- Budget setting & alerts
- Export to PDF/Excel reports
- Recurring transaction detection
- Investment tracking
- Mobile app / PWA
- Cloud deployment & sync

#### Assumptions
- Users have basic computer literacy
- CSV files follow standard format
- Indian Rupee (₹) as default currency
- Local-only data storage (privacy-first)
- Demo data is clearly labeled as synthetic

#### Risks & Limitations
| Risk | Impact | Mitigation |
|------|--------|------------|
| CSV format variations | Upload failures | Flexible validation with auto-mapping |
| Large datasets (>50k rows) | Performance lag | Pagination, sampling for charts |
| Statistical assumptions | False anomalies | Configurable threshold; explanations |
| Date parsing errors | Data loss | Multiple format support; clear errors |
| No persistence across devices | Data siloed | Document as local-first feature |

### E. Feature Prioritization (MoSCoW Framework)

#### Must Have (MVP - Non-negotiable)
- [x] Synthetic data generation (1,000 transactions, 6 months)
- [x] Dashboard with 5 key metric cards
- [x] Transaction view, add, delete with CSV persistence
- [x] Category filter, date filter, search
- [x] Category pie chart, monthly bar chart, daily line chart, payment method donut
- [x] Category-wise expense analysis with statistics
- [x] Month-over-month comparison with % change
- [x] Z-score anomaly detection (threshold 2.5)
- [x] Human-readable anomaly explanations
- [x] Rule-based smart insights (5+ insight types)
- [x] CSV upload with validation & error messages
- [x] Switch between demo/uploaded data
- [x] Professional FinTech UI (light theme, navy sidebar)

#### Should Have (Important but not critical)
- [x] Payment method distribution chart
- [x] Daily spending pattern analysis
- [x] Weekend vs weekday spending comparison
- [x] Savings rate calculation
- [x] Most expensive transaction highlight
- [x] Configurable anomaly threshold slider
- [x] Category statistical summary (mean, std, min, max)
- [x] Visual trend indicators (📈 📉 🆕)
- [x] Data source indicator badge

#### Could Have (Nice to have)
- [ ] Budget setting per category
- [ ] Recurring transaction detection
- [ ] Export insights to PDF
- [ ] Keyboard shortcuts
- [ ] Dark mode toggle
- [ ] Multiple currency support
- [ ] Transaction tags/notes
- [ ] Year-over-year comparison

#### Won't Have (This MVP)
- [ ] User authentication
- [ ] Bank API integration
- [ ] Cloud sync/database
- [ ] Mobile app
- [ ] Machine learning predictions
- [ ] Multi-user households
- [ ] Investment portfolio tracking
- [ ] Tax calculation

### F. Product Metrics

| Metric | Definition | Target (Proposed) | Measurement Method |
|--------|------------|-------------------|-------------------|
| **Weekly Active Users (WAU)** | Unique users opening app in 7-day window | 100+ | Local analytics / telemetry |
| **Monthly Active Users (MAU)** | Unique users opening app in 30-day window | 300+ | Local analytics / telemetry |
| **Transaction Entry Completion Rate** | % of started transaction forms successfully submitted | >90% | Form submit / form open events |
| **CSV Upload Success Rate** | % of uploaded CSVs passing validation | >85% | Valid uploads / total upload attempts |
| **Insights View Rate** | % of sessions where Smart Insights page visited | >60% | Page view / session events |
| **Weekly Retention (W1)** | % of new users returning in week 1 | >40% | Cohort analysis |
| **Avg Transactions per User** | Mean transactions recorded per active user | >50 | Total transactions / active users |
| **Anomaly Review Rate** | % of flagged anomalies user interacts with | >30% | Expand/click on anomaly cards |
| **Session Duration** | Average time spent per session | >5 minutes | Session timestamps |
| **Feature Adoption** | % of users using each major feature | Dashboard: 100%, Analytics: 70%, Insights: 60%, Upload: 30% | Feature-specific events |

> **Note:** These are **proposed metrics** for product evaluation. Actual measured results would require deployed analytics infrastructure. For this MVP, metrics are defined conceptually to demonstrate product thinking.

#### How Metrics Evaluate Product Success

1. **WAU/MAU** → Product stickiness and recurring value
2. **Transaction Completion Rate** → Usability of core data entry flow
3. **CSV Upload Success** → Data onboarding friction
4. **Insights View Rate** → Value perception of differentiating feature
5. **Retention** → Long-term utility vs novelty
6. **Transactions/User** → Depth of engagement
7. **Anomaly Review** → Trust in and actionability of smart features
8. **Session Duration** → Engagement quality
9. **Feature Adoption** → Which capabilities drive value

---

## 📸 Screenshots

*Add screenshots to the `screenshots/` folder after running the application.*

| Page | Description |
|------|-------------|
| **Dashboard** | Metric cards, category pie, monthly bar, daily line, payment donut |
| **Transactions** | Searchable table, add form, delete confirmation |
| **Analytics** | Category analysis, MoM comparison, payment analysis, anomaly detection |
| **Smart Insights** | Priority-coded insight cards, key metrics summary |
| **About** | Project info, tech stack, getting started guide |

---

## 🧪 Demo Data

The included `expenses.csv` contains **1,000 synthetic transactions** across 6 months:

- **Categories**: Food, Shopping, Transport, Entertainment, Healthcare, Bills, Education, Others
- **Payment Methods**: UPI (45%), Credit Card (20%), Debit Card (15%), Cash (15%), Net Banking (5%)
- **Transaction Types**: Debit (95%), Credit (5% - refunds/cashback)
- **Anomalies**: ~3% injected unusual transactions (3-8x category average)
- **Amounts**: Realistic Indian Rupee values (₹50 - ₹50,000+)
- **Reproducible**: Fixed random seed (42) for consistent demo data

> ⚠️ **All demo data is SYNTHETIC and for demonstration purposes only.**

Regenerate anytime:
```bash
python generate_data.py
```

---

## 🤝 Contributing

This is a portfolio project for a Product Intern application. While contributions aren't expected, suggestions are welcome!

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **INDmoney** for the Product Intern opportunity that inspired this project
- **Streamlit** team for the amazing framework
- **Plotly** for beautiful interactive charts
- **Pandas/NumPy** for powerful data analysis tools

---

## 📞 Contact

**Built for INDmoney Product Intern Application**

- Project: SpendWise – Smart Expense Analyzer
- Demonstrates: Product Thinking, Data Analysis, Full-Stack Development, UI/UX Design
- Timeline: 6-7 hours development

---

*Last updated: December 2025*