"""
SpendWise - Smart Expense Analyzer
Main Streamlit Application
"""

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from datetime import datetime, timedelta
import os
import sys

# Add current directory to path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from analytics import (
    load_data, save_data, add_transaction, delete_transaction,
    validate_transaction, filter_data, calculate_category_expenses,
    calculate_monthly_expenses, calculate_daily_expenses,
    calculate_payment_method_distribution, detect_anomalies,
    compare_monthly_spending, generate_insights,
    calculate_dashboard_metrics, validate_uploaded_csv,
    get_category_stats
)

# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="SpendWise - Smart Expense Analyzer",
    page_icon="💰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# CUSTOM CSS FOR PROFESSIONAL FINTECH LOOK
# ============================================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

    /* Main theme colors - adaptive to Streamlit Light & Dark mode */
    :root {
        --primary: #2563EB;
        --primary-dark: #1D4ED8;
        --success: #10B981;
        --warning: #F59E0B;
        --danger: #EF4444;
        --bg-primary: #FFFFFF;
        --bg-secondary: #F8FAFC;
        --bg-sidebar: #0F172A;
        --text-primary: #0F172A;
        --text-secondary: #475569;
        --border: #E2E8F0;
    }

    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Hide Streamlit branding while keeping sidebar toggle */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header[data-testid="stHeader"] {background: transparent;}

    /* Sidebar styling */
    [data-testid="stSidebar"] {
        background-color: var(--bg-sidebar);
        border-right: 1px solid rgba(255, 255, 255, 0.08);
    }

    [data-testid="stSidebar"] .stMarkdown,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] .stMetric label,
    [data-testid="stSidebar"] .stMetric [data-testid="stMetricValue"] {
        color: #F8FAFC !important;
    }

    [data-testid="stSidebar"] .stMetric {
        background: rgba(255, 255, 255, 0.05);
        padding: 0.75rem 1rem;
        border-radius: 10px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        margin-bottom: 0.5rem;
    }

    /* Hero header */
    .hero-banner {
        background: linear-gradient(135deg, #0F172A 0%, #1E293B 60%, #1D4ED8 100%);
        color: white;
        padding: 1.5rem 2rem;
        border-radius: 14px;
        margin-bottom: 1.5rem;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.12);
        display: flex;
        justify-content: space-between;
        align-items: center;
    }

    .hero-title {
        font-size: 1.6rem;
        font-weight: 700;
        margin: 0;
        letter-spacing: -0.02em;
    }

    .hero-subtitle {
        font-size: 0.9rem;
        color: #CBD5E1;
        margin: 0.25rem 0 0 0;
    }
    
    /* Metric cards */
    .metric-card {
        background: var(--bg-primary);
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08), 0 1px 2px rgba(0,0,0,0.06);
        border: 1px solid var(--border);
        transition: all 0.2s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 4px 6px rgba(0,0,0,0.1), 0 2px 4px rgba(0,0,0,0.06);
        transform: translateY(-2px);
    }
    
    .metric-label {
        font-size: 0.875rem;
        font-weight: 500;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: var(--text-primary);
        line-height: 1.2;
    }
    
    .metric-delta {
        font-size: 0.875rem;
        font-weight: 500;
        margin-top: 0.5rem;
    }
    
    .delta-positive { color: var(--success); }
    .delta-negative { color: var(--danger); }
    .delta-neutral { color: var(--text-secondary); }
    
    /* Section headers */
    .section-header {
        font-size: 1.25rem;
        font-weight: 600;
        color: var(--text-color, var(--text-primary));
        margin: 1.5rem 0 1rem 0;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid var(--primary);
        display: inline-block;
    }
    
    .subsection-header {
        font-size: 1rem;
        font-weight: 600;
        color: var(--text-color, var(--text-primary));
        margin: 1rem 0 0.5rem 0;
    }
    
    /* Insight cards */
    .insight-card {
        background: var(--bg-primary);
        border-radius: 10px;
        padding: 1.25rem;
        margin-bottom: 0.75rem;
        border-left: 4px solid var(--primary);
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    
    .insight-card.high { border-left-color: var(--danger); }
    .insight-card.medium { border-left-color: var(--warning); }
    .insight-card.low { border-left-color: var(--success); }
    
    .insight-title {
        font-weight: 600;
        font-size: 1rem;
        color: var(--text-primary);
        margin-bottom: 0.5rem;
    }
    
    .insight-description {
        color: var(--text-secondary);
        font-size: 0.9rem;
        line-height: 1.5;
    }
    
    .insight-badge {
        display: inline-block;
        padding: 0.25rem 0.5rem;
        border-radius: 4px;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        margin-bottom: 0.5rem;
    }
    
    .badge-high { background: #FEF2F2; color: var(--danger); }
    .badge-medium { background: #FFFBEB; color: var(--warning); }
    .badge-low { background: #F0FDF4; color: var(--success); }
    
    /* Transaction table */
    .stDataFrame {
        border-radius: 8px;
        overflow: hidden;
    }
    
    /* Form styling */
    .stForm {
        background: var(--secondary-background-color, var(--bg-secondary));
        padding: 1.5rem;
        border-radius: 12px;
        border: 1px solid var(--border);
    }
    
    /* Button styling */
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
        transition: all 0.2s ease;
    }
    
    .stButton > button[kind="primary"] {
        background: var(--primary);
        border-color: var(--primary);
    }
    
    .stButton > button[kind="primary"]:hover {
        background: var(--primary-dark);
        border-color: var(--primary-dark);
    }
    
    /* Tabs */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        padding: 0.75rem 1.5rem;
        font-weight: 500;
    }
    
    /* Expander */
    .streamlit-expanderHeader {
        font-weight: 500;
        color: var(--text-color, var(--text-primary));
    }
    
    /* Success/Error messages */
    .stSuccess, .stError, .stWarning, .stInfo {
        border-radius: 8px;
    }
    
    /* Logo in sidebar */
    .sidebar-logo {
        font-size: 1.5rem;
        font-weight: 700;
        color: white;
        margin-bottom: 2rem;
        padding: 1rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }
    
    .sidebar-logo span {
        color: #60A5FA;
    }
    
    /* Data source indicator */
    .data-source-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 500;
        margin-bottom: 1rem;
    }
    
    .data-demo { background: #DBEAFE; color: #1E40AF; }
    .data-upload { background: #F0FDF4; color: #166534; }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

def init_session_state():
    """Initialize session state variables."""
    if 'data' not in st.session_state:
        st.session_state.data = load_data()
    
    if 'data_source' not in st.session_state:
        st.session_state.data_source = 'demo' if len(st.session_state.data) > 0 else 'empty'
    
    if 'uploaded_data' not in st.session_state:
        st.session_state.uploaded_data = None
    
    if 'filters' not in st.session_state:
        st.session_state.filters = {
            'start_date': None,
            'end_date': None,
            'categories': [],
            'payment_methods': [],
            'search_text': ''
        }

init_session_state()

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def get_current_data() -> pd.DataFrame:
    """Get the currently active dataset."""
    if st.session_state.data_source == 'uploaded' and st.session_state.uploaded_data is not None:
        return st.session_state.uploaded_data
    return st.session_state.data


def format_currency(amount: float) -> str:
    """Format amount as Indian Rupees."""
    return f"Rs.{amount:,.2f}"


def format_currency_short(amount: float) -> str:
    """Format amount in compact form (K, L, Cr)."""
    if amount >= 1_00_00_000:  # 1 Crore
        return f"Rs.{amount/1_00_00_000:.2f}Cr"
    elif amount >= 1_00_000:  # 1 Lakh
        return f"Rs.{amount/1_00_000:.2f}L"
    elif amount >= 1_000:  # 1 Thousand
        return f"Rs.{amount/1_000:.1f}K"
    else:
        return f"Rs.{amount:,.2f}"


def apply_filters(df: pd.DataFrame) -> pd.DataFrame:
    """Apply session state filters to dataframe."""
    f = st.session_state.filters
    return filter_data(
        df,
        start_date=f['start_date'],
        end_date=f['end_date'],
        categories=f['categories'] if f['categories'] else None,
        payment_methods=f['payment_methods'] if f['payment_methods'] else None,
        search_text=f['search_text'] if f['search_text'] else None
    )


# ============================================================================
# SIDEBAR
# ============================================================================

with st.sidebar:
    # Logo
    st.markdown('<div class="sidebar-logo">Spend<span>Wise</span></div>', unsafe_allow_html=True)
    
    # Data source indicator
    current_data = get_current_data()
    if st.session_state.data_source == 'demo':
        st.markdown('<span class="data-source-badge data-demo">📊 Demo Data (Synthetic)</span>', unsafe_allow_html=True)
    elif st.session_state.data_source == 'uploaded':
        st.markdown('<span class="data-source-badge data-upload">📁 Your Data</span>', unsafe_allow_html=True)
    else:
        st.markdown('<span class="data-source-badge data-demo">⚠️ No Data</span>', unsafe_allow_html=True)
    
    # Navigation
    st.markdown("### Navigation")
    page = st.radio(
        "Select Page",
        ["📊 Dashboard", "💳 Transactions", "📈 Analytics", "🧠 Smart Insights", "ℹ️ About SpendWise"],
        label_visibility="collapsed"
    )
    
    st.divider()
    
    # Date Filters (Global)
    st.markdown("### 📅 Date Filters")
    
    if len(current_data) > 0:
        min_date = current_data['Date'].min().date()
        max_date = current_data['Date'].max().date()
        
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input(
                "From",
                value=st.session_state.filters['start_date'] or min_date,
                min_value=min_date,
                max_value=max_date,
                key="sidebar_start_date"
            )
        with col2:
            end_date = st.date_input(
                "To",
                value=st.session_state.filters['end_date'] or max_date,
                min_value=min_date,
                max_value=max_date,
                key="sidebar_end_date"
            )
        
        if st.button("Apply Date Filter", use_container_width=True):
            st.session_state.filters['start_date'] = pd.Timestamp(start_date)
            st.session_state.filters['end_date'] = pd.Timestamp(end_date)
            st.rerun()
        
        if st.button("Clear Date Filter", use_container_width=True):
            st.session_state.filters['start_date'] = None
            st.session_state.filters['end_date'] = None
            st.rerun()
    else:
        st.info("No data available. Generate demo data or upload CSV.")
    
    st.divider()
    
    # Category Filter
    if len(current_data) > 0:
        st.markdown("### 🏷️ Category Filter")
        all_categories = sorted(current_data['Category'].unique())
        selected_categories = st.multiselect(
            "Select Categories",
            all_categories,
            default=st.session_state.filters['categories'],
            key="sidebar_categories"
        )
        if selected_categories != st.session_state.filters['categories']:
            st.session_state.filters['categories'] = selected_categories
            st.rerun()
    
    st.divider()
    
    # Data Management
    st.markdown("### 🔧 Data Management")
    
    if st.button("🔄 Regenerate Demo Data", use_container_width=True):
        with st.spinner("Generating synthetic data..."):
            import generate_data
            generate_data.main()
            st.session_state.data = load_data()
            st.session_state.data_source = 'demo'
            st.session_state.uploaded_data = None
            st.success("Demo data regenerated!")
            st.rerun()
    
    # CSV Upload
    uploaded_file = st.file_uploader(
        "Upload Your Expense CSV",
        type=['csv'],
        help="Upload a CSV with columns: Transaction_ID, Date, Category, Description, Amount, Payment_Method, Transaction_Type"
    )
    
    if uploaded_file is not None:
        file_id = f"{uploaded_file.name}_{uploaded_file.size}"
        if st.session_state.get('last_uploaded_file') != file_id:
            try:
                uploaded_df = pd.read_csv(uploaded_file)
                is_valid, errors, cleaned_df = validate_uploaded_csv(uploaded_df)
                
                if errors:
                    for error in errors:
                        if "will be skipped" in error or "Removing them" in error:
                            st.warning(error)
                        else:
                            st.error(error)
                
                if is_valid:
                    st.session_state.uploaded_data = cleaned_df
                    st.session_state.data_source = 'uploaded'
                    st.session_state.last_uploaded_file = file_id
                    st.success(f"✅ Loaded {len(cleaned_df)} transactions from your CSV!")
                    st.rerun()
                else:
                    st.error("Failed to load CSV. Please check the format.")
            except Exception as e:
                st.error(f"Error reading CSV: {str(e)}")
    
    if st.session_state.data_source == 'uploaded':
        if st.button("🔙 Switch to Demo Data", use_container_width=True):
            st.session_state.data_source = 'demo'
            st.session_state.uploaded_data = None
            st.session_state.last_uploaded_file = None
            st.rerun()
    
    st.divider()
    
    # Stats Summary
    if len(current_data) > 0:
        st.markdown("### 📋 Quick Stats")
        expenses = current_data[current_data['Transaction_Type'] == 'Debit']
        st.metric("Total Transactions", len(expenses))
        st.metric("Total Expenses", format_currency(expenses['Amount'].sum()))
        st.metric("Categories", expenses['Category'].nunique())
        st.metric("Date Range", f"{expenses['Date'].min().strftime('%b %Y')} - {expenses['Date'].max().strftime('%b %Y')}")

# ============================================================================
# MAIN CONTENT
# ============================================================================

# Apply filters
filtered_data = apply_filters(current_data)
expenses = filtered_data[filtered_data['Transaction_Type'] == 'Debit']

# Page routing
if page == "📊 Dashboard":
    # ========================================================================
    # DASHBOARD PAGE
    # ========================================================================
    st.title("📊 Dashboard")
    st.caption("Overview of your financial health at a glance")
    
    if len(expenses) == 0:
        st.warning("No expense data available for the selected filters.")
        st.info("👈 Adjust your filters in the sidebar or add transactions to get started.")
    else:
        # Calculate metrics
        metrics = calculate_dashboard_metrics(current_data)  # Use full data for dashboard metrics
        
        # Metric Cards Row 1
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            delta_color = "normal"
            delta_value = ""
            if metrics['monthly_change_pct'] != 0:
                delta_value = f"{metrics['monthly_change_pct']:+.1f}% vs last month"
                delta_color = "inverse" if metrics['monthly_change_pct'] > 0 else "normal"
            
            st.metric(
                "Total Expenses",
                format_currency(metrics['total_expenses']),
                delta=delta_value if delta_value else None,
                delta_color=delta_color
            )
        
        with col2:
            st.metric(
                "This Month",
                format_currency(metrics['current_month_total']),
                delta=f"{metrics['monthly_change_pct']:+.1f}%" if metrics['monthly_change_pct'] != 0 else None,
                delta_color="inverse" if metrics['monthly_change_pct'] > 0 else "normal"
            )
        
        with col3:
            st.metric(
                "Avg Daily Spending",
                format_currency(metrics['average_daily_spending'])
            )
        
        with col4:
            st.metric(
                "Total Transactions",
                f"{metrics['total_transactions']:,}"
            )
        
        # Metric Cards Row 2
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric(
                "Top Category",
                metrics['highest_category'],
                delta=format_currency(metrics['highest_category_amount'])
            )
        
        with col2:
            most_exp = metrics['most_expensive_transaction']
            st.metric(
                "Largest Expense",
                format_currency(most_exp['amount']),
                delta=f"{most_exp['category']} - {most_exp['description'][:30]}"
            )
        
        with col3:
            st.metric(
                "Credits Received",
                format_currency(metrics['total_credits']),
                delta="Income/Refunds"
            )
        
        with col4:
            st.metric(
                "Net Spending",
                format_currency(metrics['net_spending']),
                delta="Expenses - Credits"
            )
        
        st.divider()
        
        # Charts Row 1: Category Pie + Monthly Bar
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown('<div class="section-header">💰 Spending by Category</div>', unsafe_allow_html=True)
            cat_expenses = calculate_category_expenses(expenses)
            if len(cat_expenses) > 0:
                fig_pie = px.pie(
                    cat_expenses,
                    values='Total_Amount',
                    names='Category',
                    hole=0.45,
                    color_discrete_sequence=px.colors.qualitative.Set3
                )
                fig_pie.update_traces(
                    textposition='inside',
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>Amount: Rs.%{value:,.2f}<br>Percentage: %{percent}<extra></extra>'
                )
                fig_pie.update_layout(
                    showlegend=True,
                    legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.05),
                    margin=dict(t=20, b=20, l=20, r=120),
                    height=350
                )
                st.plotly_chart(fig_pie, use_container_width=True)
                
                # Category breakdown table
                with st.expander("View Category Details"):
                    display_df = cat_expenses.copy()
                    display_df['Total_Amount'] = display_df['Total_Amount'].apply(format_currency)
                    display_df['Avg_Amount'] = display_df['Avg_Amount'].apply(format_currency)
                    display_df.columns = ['Category', 'Total Amount', 'Transactions', 'Avg Amount']
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
            else:
                st.info("No category data available.")
        
        with col2:
            st.markdown('<div class="section-header">📅 Monthly Spending Trend</div>', unsafe_allow_html=True)
            monthly_expenses = calculate_monthly_expenses(current_data)  # Use full data for trend
            if len(monthly_expenses) > 0:
                fig_bar = px.bar(
                    monthly_expenses,
                    x='YearMonth',
                    y='Total_Amount',
                    color='Total_Amount',
                    color_continuous_scale='Blues',
                    text='Total_Amount'
                )
                fig_bar.update_traces(
                    texttemplate='Rs.%{text:,.0f}',
                    textposition='outside',
                    hovertemplate='<b>%{x}</b><br>Total: Rs.%{y:,.2f}<extra></extra>'
                )
                fig_bar.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Amount (Rs.)",
                    showlegend=False,
                    coloraxis_showscale=False,
                    margin=dict(t=20, b=40, l=40, r=20),
                    height=350,
                    yaxis=dict(range=[0, monthly_expenses['Total_Amount'].max() * 1.2])
                )
                st.plotly_chart(fig_bar, use_container_width=True)
                
                with st.expander("View Monthly Details"):
                    display_df = monthly_expenses.copy()
                    display_df['Total_Amount'] = display_df['Total_Amount'].apply(format_currency)
                    display_df.columns = ['Month', 'Total Amount', 'Transactions']
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
            else:
                st.info("No monthly data available.")
        
        # Charts Row 2: Daily Line + Payment Method
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown('<div class="section-header">📈 Daily Spending Pattern</div>', unsafe_allow_html=True)
            daily_expenses = calculate_daily_expenses(expenses)
            if len(daily_expenses) > 0:
                fig_line = px.line(
                    daily_expenses,
                    x='Date',
                    y='Total_Amount',
                    markers=True,
                    line_shape='spline'
                )
                fig_line.update_traces(
                    line=dict(color='#0066CC', width=2),
                    marker=dict(size=6, color='#0066CC'),
                    hovertemplate='<b>%{x}</b><br>Spent: Rs.%{y:,.2f}<extra></extra>'
                )
                fig_line.update_layout(
                    xaxis_title="Date",
                    yaxis_title="Amount (Rs.)",
                    margin=dict(t=20, b=40, l=40, r=20),
                    height=350,
                    hovermode='x unified'
                )
                st.plotly_chart(fig_line, use_container_width=True)
                
                with st.expander("View Daily Details"):
                    display_df = daily_expenses.copy()
                    display_df['Total_Amount'] = display_df['Total_Amount'].apply(format_currency)
                    display_df.columns = ['Date', 'Total Amount', 'Transactions']
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
            else:
                st.info("No daily data for selected period.")
        
        with col2:
            st.markdown('<div class="section-header">💳 Payment Method Distribution</div>', unsafe_allow_html=True)
            pm_dist = calculate_payment_method_distribution(expenses)
            if len(pm_dist) > 0:
                fig_pm = px.pie(
                    pm_dist,
                    values='Total_Amount',
                    names='Payment_Method',
                    hole=0.4,
                    color_discrete_sequence=px.colors.qualitative.Pastel
                )
                fig_pm.update_traces(
                    textposition='inside',
                    textinfo='percent+label',
                    hovertemplate='<b>%{label}</b><br>Amount: Rs.%{value:,.2f}<br>Transactions: %{customdata}<extra></extra>',
                    customdata=pm_dist['Transaction_Count']
                )
                fig_pm.update_layout(
                    showlegend=True,
                    legend=dict(orientation="v", yanchor="middle", y=0.5, xanchor="left", x=1.05),
                    margin=dict(t=20, b=20, l=20, r=120),
                    height=350
                )
                st.plotly_chart(fig_pm, use_container_width=True)
                
                with st.expander("View Payment Method Details"):
                    display_df = pm_dist.copy()
                    display_df['Total_Amount'] = display_df['Total_Amount'].apply(format_currency)
                    display_df.columns = ['Payment Method', 'Total Amount', 'Transactions']
                    st.dataframe(display_df, use_container_width=True, hide_index=True)
            else:
                st.info("No payment method data available.")

elif page == "💳 Transactions":
    # ========================================================================
    # TRANSACTIONS PAGE
    # ========================================================================
    st.title("💳 Transaction Management")
    st.caption("View, add, and manage your expense transactions")
    
    # Add Transaction Form
    with st.expander("➕ Add New Transaction", expanded=False):
        with st.form("add_transaction_form", clear_on_submit=True):
            col1, col2, col3 = st.columns(3)
            
            with col1:
                trans_date = st.date_input("Date*", value=datetime.now().date(), max_value=datetime.now().date())
                category = st.selectbox("Category*", [
                    'Food', 'Shopping', 'Transport', 'Entertainment',
                    'Healthcare', 'Bills', 'Education', 'Others'
                ])
                payment_method = st.selectbox("Payment Method*", [
                    'UPI', 'Credit Card', 'Debit Card', 'Cash', 'Net Banking'
                ])
            
            with col2:
                description = st.text_input("Description*", placeholder="e.g., Lunch at office canteen")
                amount = st.number_input("Amount (Rs.)*", min_value=0.01, step=1.0, format="%.2f")
                trans_type = st.selectbox("Type*", ['Debit', 'Credit'])
            
            with col3:
                st.write("")  # Spacer
                st.write("")
                submitted = st.form_submit_button("Add Transaction", type="primary", use_container_width=True)
            
            if submitted:
                transaction = {
                    'Date': trans_date,
                    'Category': category,
                    'Description': description,
                    'Amount': amount,
                    'Payment_Method': payment_method,
                    'Transaction_Type': trans_type
                }
                
                is_valid, error = validate_transaction(transaction)
                if is_valid:
                    # Add to appropriate dataset
                    if st.session_state.data_source == 'uploaded' and st.session_state.uploaded_data is not None:
                        st.session_state.uploaded_data = add_transaction(st.session_state.uploaded_data, transaction)
                        save_data(st.session_state.uploaded_data)
                    else:
                        st.session_state.data = add_transaction(st.session_state.data, transaction)
                        save_data(st.session_state.data)
                    
                    st.success(f"✅ Transaction added successfully! (Rs.{amount:,.2f} - {category})")
                    st.rerun()
                else:
                    st.error(f"Validation Error: {error}")
    
    st.divider()
    
    # Transaction List with Filters
    st.markdown('<div class="section-header">📋 All Transactions</div>', unsafe_allow_html=True)
    
    # Inline filters
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        search_text = st.text_input("🔍 Search Description", 
                                     value=st.session_state.filters['search_text'],
                                     placeholder="Search...")
        if search_text != st.session_state.filters['search_text']:
            st.session_state.filters['search_text'] = search_text
            st.rerun()
    
    with col2:
        if len(current_data) > 0:
            cat_options = ['All'] + sorted(current_data['Category'].unique().tolist())
            cat_filter = st.selectbox("🏷️ Category", cat_options,
                                       index=0 if not st.session_state.filters['categories'] else 
                                       cat_options.index(st.session_state.filters['categories'][0]) if st.session_state.filters['categories'] else 0)
            new_cats = [] if cat_filter == 'All' else [cat_filter]
            if new_cats != st.session_state.filters['categories']:
                st.session_state.filters['categories'] = new_cats
                st.rerun()
    
    with col3:
        if len(current_data) > 0:
            pm_options = ['All'] + sorted(current_data['Payment_Method'].unique().tolist())
            pm_filter = st.selectbox("💳 Payment Method", pm_options)
            # Note: payment method filter not in session state for simplicity
    
    with col4:
        if st.button("🔄 Reset All Filters", use_container_width=True):
            st.session_state.filters = {
                'start_date': None, 'end_date': None,
                'categories': [], 'payment_methods': [], 'search_text': ''
            }
            st.rerun()
    
    # Display transactions
    if len(expenses) == 0:
        st.info("No transactions found. Add a transaction or adjust your filters.")
    else:
        # Prepare display dataframe
        display_df = expenses.sort_values('Date', ascending=False).copy()
        display_df['Date'] = display_df['Date'].dt.strftime('%Y-%m-%d')
        display_df['Amount'] = display_df['Amount'].apply(lambda x: f"Rs.{x:,.2f}")
        
        # Select columns to show
        show_cols = ['Transaction_ID', 'Date', 'Category', 'Description', 'Amount', 'Payment_Method', 'Transaction_Type']
        display_df = display_df[show_cols]
        
        # Display with selection
        event = st.dataframe(
            display_df,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Transaction_ID": st.column_config.TextColumn("ID", width="small"),
                "Date": st.column_config.TextColumn("Date", width="small"),
                "Category": st.column_config.TextColumn("Category", width="medium"),
                "Description": st.column_config.TextColumn("Description", width="large"),
                "Amount": st.column_config.TextColumn("Amount", width="small"),
                "Payment_Method": st.column_config.TextColumn("Payment", width="small"),
                "Transaction_Type": st.column_config.TextColumn("Type", width="small"),
            },
            on_select="rerun",
            selection_mode="single-row"
        )
        
        # Delete functionality
        if event.selection.rows:
            selected_idx = event.selection.rows[0]
            selected_id = display_df.iloc[selected_idx]['Transaction_ID']
            
            col1, col2, col3 = st.columns([2, 1, 1])
            with col2:
                if st.button("🗑️ Delete Selected", type="secondary", use_container_width=True):
                    if st.session_state.data_source == 'uploaded' and st.session_state.uploaded_data is not None:
                        st.session_state.uploaded_data = delete_transaction(st.session_state.uploaded_data, selected_id)
                        save_data(st.session_state.uploaded_data)
                    else:
                        st.session_state.data = delete_transaction(st.session_state.data, selected_id)
                        save_data(st.session_state.data)
                    st.success(f"Deleted transaction {selected_id}")
                    st.rerun()
            
            with col3:
                if st.button("Cancel", use_container_width=True):
                    st.rerun()
        
        # Summary stats
        st.caption(f"Showing {len(expenses)} transactions | Total: {format_currency(expenses['Amount'].sum())}")

elif page == "📈 Analytics":
    # ========================================================================
    # ANALYTICS PAGE
    # ========================================================================
    st.title("📈 Expense Analytics")
    st.caption("Deep dive into your spending patterns")
    
    if len(expenses) == 0:
        st.warning("No expense data available for the selected filters.")
    else:
        # Tabs for different analyses
        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Category Analysis", "📅 Time Analysis", 
            "💳 Payment Analysis", "🔍 Anomaly Detection"
        ])
        
        with tab1:
            st.markdown('<div class="section-header">Category-wise Expense Analysis</div>', unsafe_allow_html=True)
            
            cat_expenses = calculate_category_expenses(expenses)
            
            if len(cat_expenses) > 0:
                # Bar chart
                fig_cat_bar = px.bar(
                    cat_expenses,
                    x='Category',
                    y='Total_Amount',
                    color='Total_Amount',
                    color_continuous_scale='Viridis',
                    text='Total_Amount',
                    hover_data=['Transaction_Count', 'Avg_Amount']
                )
                fig_cat_bar.update_traces(
                    texttemplate='Rs.%{text:,.0f}',
                    textposition='outside',
                    hovertemplate='<b>%{x}</b><br>Total: Rs.%{y:,.2f}<br>Transactions: %{customdata[0]}<br>Avg: Rs.%{customdata[1]:,.2f}<extra></extra>'
                )
                fig_cat_bar.update_layout(
                    xaxis_title="Category",
                    yaxis_title="Total Amount (Rs.)",
                    showlegend=False,
                    coloraxis_showscale=False,
                    margin=dict(t=20, b=40, l=40, r=20),
                    height=400,
                    yaxis=dict(range=[0, cat_expenses['Total_Amount'].max() * 1.2])
                )
                st.plotly_chart(fig_cat_bar, use_container_width=True)
                
                # Detailed table
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown('<div class="subsection-header">Category Summary</div>', unsafe_allow_html=True)
                    display_cat = cat_expenses.copy()
                    display_cat['Total_Amount'] = display_cat['Total_Amount'].apply(format_currency)
                    display_cat['Avg_Amount'] = display_cat['Avg_Amount'].apply(format_currency)
                    display_cat.columns = ['Category', 'Total Amount', 'Transactions', 'Avg/Transaction']
                    st.dataframe(display_cat, use_container_width=True, hide_index=True)
                
                with col2:
                    st.markdown('<div class="subsection-header">Category Statistics</div>', unsafe_allow_html=True)
                    # Statistical details for each category
                    stats_data = []
                    for cat in cat_expenses['Category']:
                        stats = get_category_stats(expenses, cat)
                        stats_data.append({
                            'Category': cat,
                            'Mean': format_currency(stats['mean']),
                            'Std Dev': format_currency(stats['std']),
                            'Min': format_currency(stats['min']),
                            'Max': format_currency(stats['max']),
                            'Count': stats['count']
                        })
                    stats_df = pd.DataFrame(stats_data)
                    st.dataframe(stats_df, use_container_width=True, hide_index=True)
        
        with tab2:
            st.markdown('<div class="section-header">Time-based Analysis</div>', unsafe_allow_html=True)
            
            # Monthly comparison
            monthly = calculate_monthly_expenses(current_data)
            if len(monthly) > 1:
                fig_monthly = px.line(
                    monthly,
                    x='YearMonth',
                    y='Total_Amount',
                    markers=True,
                    line_shape='spline',
                    text='Total_Amount'
                )
                fig_monthly.update_traces(
                    line=dict(color='#0066CC', width=3),
                    marker=dict(size=8, color='#0066CC'),
                    texttemplate='Rs.%{text:,.0f}',
                    textposition='top center',
                    hovertemplate='<b>%{x}</b><br>Total: Rs.%{y:,.2f}<extra></extra>'
                )
                fig_monthly.update_layout(
                    xaxis_title="Month",
                    yaxis_title="Total Expenses (Rs.)",
                    margin=dict(t=20, b=40, l=40, r=20),
                    height=350,
                    hovermode='x unified'
                )
                st.plotly_chart(fig_monthly, use_container_width=True)
            
            # Month-over-month comparison
            st.markdown('<div class="subsection-header">Month-over-Month Comparison</div>', unsafe_allow_html=True)
            comparison = compare_monthly_spending(current_data)
            if len(comparison) > 0:
                display_comp = comparison.copy()
                display_comp['Current_Month_Amount'] = display_comp['Current_Month_Amount'].apply(format_currency)
                display_comp['Previous_Month_Amount'] = display_comp['Previous_Month_Amount'].apply(format_currency)
                display_comp.columns = ['Category', 'Current Month', 'Previous Month', 'Change (Rs.)', 'Change (%)', 'Trend']
                st.dataframe(display_comp, use_container_width=True, hide_index=True)
                
                # Visual comparison
                fig_comp = px.bar(
                    comparison,
                    x='Category',
                    y=['Previous_Month_Amount', 'Current_Month_Amount'],
                    barmode='group',
                    color_discrete_sequence=['#94A3B8', '#0066CC']
                )
                fig_comp.update_layout(
                    xaxis_title="Category",
                    yaxis_title="Amount (Rs.)",
                    legend_title="Month",
                    margin=dict(t=20, b=40, l=40, r=20),
                    height=350
                )
                fig_comp.for_each_trace(lambda t: t.update(name='Previous Month' if t.name == 'Previous_Month_Amount' else 'Current Month'))
                st.plotly_chart(fig_comp, use_container_width=True)
            else:
                st.info("Need at least 2 months of data for comparison.")
        
        with tab3:
            st.markdown('<div class="section-header">Payment Method Analysis</div>', unsafe_allow_html=True)
            
            pm_dist = calculate_payment_method_distribution(expenses)
            if len(pm_dist) > 0:
                col1, col2 = st.columns(2)
                
                with col1:
                    fig_pm_bar = px.bar(
                        pm_dist,
                        x='Payment_Method',
                        y='Total_Amount',
                        color='Payment_Method',
                        text='Total_Amount',
                        color_discrete_sequence=px.colors.qualitative.Set2
                    )
                    fig_pm_bar.update_traces(
                        texttemplate='Rs.%{text:,.0f}',
                        textposition='outside',
                        hovertemplate='<b>%{x}</b><br>Total: Rs.%{y:,.2f}<br>Transactions: %{customdata}<extra></extra>',
                        customdata=pm_dist['Transaction_Count']
                    )
                    fig_pm_bar.update_layout(
                        xaxis_title="Payment Method",
                        yaxis_title="Total Amount (Rs.)",
                        showlegend=False,
                        margin=dict(t=20, b=40, l=40, r=20),
                        height=350,
                        yaxis=dict(range=[0, pm_dist['Total_Amount'].max() * 1.2])
                    )
                    st.plotly_chart(fig_pm_bar, use_container_width=True)
                
                with col2:
                    fig_pm_pie = px.pie(
                        pm_dist,
                        values='Transaction_Count',
                        names='Payment_Method',
                        hole=0.4,
                        title="Transaction Count by Method",
                        color_discrete_sequence=px.colors.qualitative.Set2
                    )
                    fig_pm_pie.update_traces(
                        textposition='inside',
                        textinfo='percent+label'
                    )
                    fig_pm_pie.update_layout(
                        margin=dict(t=40, b=20, l=20, r=20),
                        height=350
                    )
                    st.plotly_chart(fig_pm_pie, use_container_width=True)
                
                # Table
                display_pm = pm_dist.copy()
                display_pm['Total_Amount'] = display_pm['Total_Amount'].apply(format_currency)
                display_pm.columns = ['Payment Method', 'Total Amount', 'Transaction Count']
                st.dataframe(display_pm, use_container_width=True, hide_index=True)
        
        with tab4:
            st.markdown('<div class="section-header">Unusual Expense Detection</div>', unsafe_allow_html=True)
            st.caption("Transactions that are statistically unusual compared to your normal spending in each category (Z-score > 2.5)")
            
            # Threshold slider
            threshold = st.slider("Anomaly Threshold (Z-score)", 1.5, 4.0, 2.5, 0.1,
                                  help="Lower = more sensitive, Higher = only extreme outliers")
            
            anomalies = detect_anomalies(current_data, threshold=threshold)
            
            if len(anomalies) > 0:
                st.warning(f"⚠️ Found {len(anomalies)} unusual transaction(s)")
                
                for _, anomaly in anomalies.iterrows():
                    with st.expander(
                        f"🔴 {anomaly['Category']} - {format_currency(anomaly['Amount'])} "
                        f"(Z-score: {anomaly['Z_Score']}) - {anomaly['Date'].strftime('%Y-%m-%d')}"
                    ):
                        col1, col2 = st.columns(2)
                        with col1:
                            st.write(f"**Transaction ID:** {anomaly['Transaction_ID']}")
                            st.write(f"**Description:** {anomaly['Description']}")
                            st.write(f"**Payment Method:** {anomaly['Payment_Method']}")
                            st.write(f"**Amount:** {format_currency(anomaly['Amount'])}")
                        with col2:
                            st.write(f"**Category Average:** {format_currency(anomaly['Category_Mean'])}")
                            st.write(f"**Category Std Dev:** {format_currency(anomaly['Category_Std'])}")
                            st.write(f"**Z-Score:** {anomaly['Z_Score']}")
                            st.write(f"**Typical Range:** {format_currency(max(0, anomaly['Category_Mean'] - 2*anomaly['Category_Std']))} - {format_currency(anomaly['Category_Mean'] + 2*anomaly['Category_Std'])}")
                        
                        st.markdown("**Explanation:**")
                        st.info(anomaly['Explanation'])
                
                # Summary table
                st.markdown('<div class="subsection-header">All Anomalies Summary</div>', unsafe_allow_html=True)
                summary_df = anomalies[['Transaction_ID', 'Date', 'Category', 'Description', 'Amount', 'Z_Score']].copy()
                summary_df['Amount'] = summary_df['Amount'].apply(format_currency)
                summary_df['Date'] = summary_df['Date'].dt.strftime('%Y-%m-%d')
                st.dataframe(summary_df, use_container_width=True, hide_index=True)
            else:
                st.success("✅ No unusual transactions detected at this threshold.")
                st.info("Your spending patterns appear consistent across all categories.")

elif page == "🧠 Smart Insights":
    # ========================================================================
    # SMART INSIGHTS PAGE
    # ========================================================================
    st.title("🧠 Smart Spending Insights")
    st.caption("AI-powered analysis of your financial behavior")
    
    if len(expenses) == 0:
        st.warning("No expense data available. Add transactions to generate insights.")
    else:
        insights = generate_insights(current_data)
        
        if not insights:
            st.info("No insights available yet. Add more transaction data.")
        else:
            # Group by severity
            high_insights = [i for i in insights if i['severity'] == 'high']
            medium_insights = [i for i in insights if i['severity'] == 'medium']
            low_insights = [i for i in insights if i['severity'] == 'low']
            
            # Display high severity first
            for insight_list, severity_label in [
                (high_insights, "🔴 High Priority"),
                (medium_insights, "🟡 Medium Priority"),
                (low_insights, "🟢 Low Priority")
            ]:
                if insight_list:
                    st.markdown(f'<div class="subsection-header">{severity_label}</div>', unsafe_allow_html=True)
                    
                    for insight in insight_list:
                        badge_class = f"badge-{insight['severity']}"
                        st.markdown(f"""
                        <div class="insight-card {insight['severity']}">
                            <span class="insight-badge {badge_class}">{insight['type'].capitalize()}</span>
                            <div class="insight-title">{insight['title']}</div>
                            <div class="insight-description">{insight['description']}</div>
                        </div>
                        """, unsafe_allow_html=True)
            
            st.divider()
            
            # Key Metrics Summary
            st.markdown('<div class="section-header">📊 Key Financial Metrics</div>', unsafe_allow_html=True)
            
            metrics = calculate_dashboard_metrics(current_data)
            
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("**Spending Overview**")
                st.write(f"• Total Expenses: {format_currency(metrics['total_expenses'])}")
                st.write(f"• This Month: {format_currency(metrics['current_month_total'])}")
                st.write(f"• Last Month: {format_currency(metrics['previous_month_total'])}")
                mom_color = "🔴" if metrics['monthly_change_pct'] > 0 else "🟢"
                st.write(f"• MoM Change: {mom_color} {metrics['monthly_change_pct']:+.1f}%")
            
            with col2:
                st.markdown("**Daily Patterns**")
                st.write(f"• Avg Daily: {format_currency(metrics['average_daily_spending'])}")
                st.write(f"• Total Transactions: {metrics['total_transactions']:,}")
                st.write(f"• Top Category: {metrics['highest_category']} ({format_currency(metrics['highest_category_amount'])})")
                most_exp = metrics['most_expensive_transaction']
                st.write(f"• Largest Expense: {format_currency(most_exp['amount'])} ({most_exp['category']})")
            
            with col3:
                st.markdown("**Cash Flow**")
                st.write(f"• Credits/Income: {format_currency(metrics['total_credits'])}")
                st.write(f"• Net Spending: {format_currency(metrics['net_spending'])}")
                
                # Savings rate
                if metrics['total_credits'] > 0:
                    savings_rate = (metrics['total_credits'] - metrics['net_spending']) / metrics['total_credits'] * 100
                    st.write(f"• Savings Rate: {savings_rate:.1f}%")
                
                # Anomaly count
                anomalies = detect_anomalies(current_data)
                st.write(f"• Unusual Transactions: {len(anomalies)}")

elif page == "ℹ️ About SpendWise":
    # ========================================================================
    # ABOUT PAGE
    # ========================================================================
    st.title("ℹ️ About SpendWise")
    
    st.markdown("""
    ### Smart Expense Analyzer
    
    **SpendWise** is a personal finance management application designed to help users 
    understand their spending behavior through intelligent analytics and actionable insights.
    """)
    
    st.divider()
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        #### 🎯 Problem Statement
        People often track expenses manually or use basic trackers that only display 
        transaction histories. They struggle to:
        - Understand spending patterns
        - Identify unusual expenses  
        - Compare monthly financial behavior
        - Make data-driven budgeting decisions
        
        #### 💡 Solution
        SpendWise converts raw transaction data into understandable financial insights:
        - **Unusual Expense Detection** using statistical anomaly detection
        - **Month-over-Month Comparison** with percentage changes
        - **Spending Pattern Analysis** with category breakdowns
        - **Smart Saving Suggestions** based on actual data
        """)
    
    with col2:
        st.markdown("""
        #### 🛠️ Technology Stack
        - **Python** - Core application logic
        - **Streamlit** - Web application framework
        - **Pandas** - Data processing & analysis
        - **NumPy** - Statistical calculations
        - **Plotly** - Interactive visualizations
        - **CSV** - Local data storage
        
        #### 🔑 Key Features
        - 📊 Interactive Dashboard with KPIs
        - 💳 Full Transaction Management (CRUD)
        - 📈 Multi-dimensional Analytics
        - 🧠 AI-Powered Smart Insights
        - 📁 CSV Upload with Validation
        - 🎨 Professional FinTech UI/UX
        """)
    
    st.divider()
    
    st.markdown("""
    #### 📝 Data Disclaimer
    > **Important:** The demo data included with SpendWise is **entirely synthetic** 
    > and generated for demonstration purposes only. It does not represent real 
    > financial transactions or any actual user data.
    
    When you upload your own CSV, your data remains **local** on your machine 
    and is never sent to any external servers.
    """)
    
    st.markdown("""
    #### 👨‍💻 Built For
    This project was developed as a portfolio project for a **Product Intern application at INDmoney**, 
    demonstrating skills in:
    - Product thinking & requirement analysis
    - Data analysis & statistical modeling
    - Full-stack application development
    - UI/UX design for FinTech
    - Technical documentation
    """)
    
    st.divider()
    
    st.markdown("""
    #### 📄 Project Structure
    ```
    SpendWise/
    ├── main.py              # Streamlit application
    ├── generate_data.py     # Synthetic data generator
    ├── analytics.py         # Core analytics functions
    ├── expenses.csv         # Demo dataset
    ├── requirements.txt     # Python dependencies
    ├── README.md           # Product documentation
    ├── assets/
    │   └── logo.png        # App logo
    └── screenshots/        # App screenshots
    ```
    """)
    
    st.markdown("""
    #### 🚀 Getting Started
    ```bash
    # 1. Create virtual environment
    python -m venv .venv
    
    # 2. Activate environment
    .venv\\Scripts\\activate    # Windows
    # source .venv/bin/activate  # Mac/Linux
    
    # 3. Install dependencies
    pip install -r requirements.txt
    
    # 4. Generate demo data
    python generate_data.py
    
    # 5. Launch application
    streamlit run main.py
    ```
    """)
    
    st.markdown("---")
    st.caption("SpendWise v1.0 | Built with ❤️ for INDmoney Product Intern Application | © 2025")

# ============================================================================
# FOOTER
# ============================================================================

st.markdown("""
<hr style="margin-top: 3rem; border-color: var(--border);">
<div style="text-align: center; color: var(--text-secondary); font-size: 0.8rem; padding: 1rem;">
    SpendWise - Smart Expense Analyzer | Demo Data is Synthetic | Built for INDmoney Product Intern Application
</div>
""", unsafe_allow_html=True)