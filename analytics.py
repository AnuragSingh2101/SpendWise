"""
SpendWise - Core Analytics Module
Contains all data processing, analysis, and insight generation functions.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional, Any
import warnings
warnings.filterwarnings('ignore')


# ============================================================================
# DATA LOADING & SAVING
# ============================================================================

def load_data(filepath: str = 'expenses.csv') -> pd.DataFrame:
    """
    Load expense data from CSV file.
    
    Args:
        filepath: Path to the CSV file
        
    Returns:
        DataFrame with parsed dates
    """
    try:
        df = pd.read_csv(filepath)
        df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
        # Drop rows with invalid dates
        df = df.dropna(subset=['Date'])
        # Ensure Amount is numeric
        df['Amount'] = pd.to_numeric(df['Amount'], errors='coerce')
        df = df.dropna(subset=['Amount'])
        return df.reset_index(drop=True)
    except FileNotFoundError:
        return pd.DataFrame(columns=['Transaction_ID', 'Date', 'Category', 
                                      'Description', 'Amount', 'Payment_Method', 
                                      'Transaction_Type'])
    except Exception as e:
        print(f"Error loading data: {e}")
        return pd.DataFrame()


def save_data(df: pd.DataFrame, filepath: str = 'expenses.csv') -> bool:
    """
    Save expense data to CSV file.
    
    Args:
        df: DataFrame to save
        filepath: Path to save the CSV
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Ensure Date is string format for CSV
        save_df = df.copy()
        if 'Date' in save_df.columns:
            save_df['Date'] = pd.to_datetime(save_df['Date']).dt.strftime('%Y-%m-%d')
        save_df.to_csv(filepath, index=False)
        return True
    except Exception as e:
        print(f"Error saving data: {e}")
        return False


# ============================================================================
# TRANSACTION MANAGEMENT
# ============================================================================

def add_transaction(df: pd.DataFrame, transaction: Dict[str, Any]) -> pd.DataFrame:
    """
    Add a new transaction to the DataFrame.
    
    Args:
        df: Current DataFrame
        transaction: Dictionary with transaction details
        
    Returns:
        Updated DataFrame
    """
    # Generate new Transaction_ID
    if len(df) > 0 and 'Transaction_ID' in df.columns:
        try:
            max_id = df['Transaction_ID'].str.extract(r'TXN(\d+)').astype(int).max().values[0]
            new_id = f"TXN{max_id + 1:06d}"
        except:
            new_id = f"TXN{len(df) + 1:06d}"
    else:
        new_id = "TXN000001"
    
    new_transaction = {
        'Transaction_ID': new_id,
        'Date': pd.to_datetime(transaction['Date']),
        'Category': transaction['Category'],
        'Description': transaction['Description'],
        'Amount': float(transaction['Amount']),
        'Payment_Method': transaction['Payment_Method'],
        'Transaction_Type': transaction['Transaction_Type']
    }
    
    new_df = pd.concat([df, pd.DataFrame([new_transaction])], ignore_index=True)
    return new_df


def delete_transaction(df: pd.DataFrame, transaction_id: str) -> pd.DataFrame:
    """
    Delete a transaction by ID.
    
    Args:
        df: Current DataFrame
        transaction_id: Transaction_ID to delete
        
    Returns:
        Updated DataFrame
    """
    return df[df['Transaction_ID'] != transaction_id].reset_index(drop=True)


def validate_transaction(transaction: Dict[str, Any]) -> Tuple[bool, str]:
    """
    Validate transaction data.
    
    Args:
        transaction: Transaction dictionary
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    required_fields = ['Date', 'Category', 'Description', 'Amount', 
                       'Payment_Method', 'Transaction_Type']
    
    for field in required_fields:
        if field not in transaction or not transaction[field]:
            return False, f"Missing required field: {field}"
    
    # Validate date
    try:
        pd.to_datetime(transaction['Date'])
    except:
        return False, "Invalid date format. Use YYYY-MM-DD."
    
    # Validate amount
    try:
        amount = float(transaction['Amount'])
        if amount <= 0:
            return False, "Amount must be positive."
    except:
        return False, "Invalid amount. Must be a number."
    
    # Validate category
    valid_categories = ['Food', 'Shopping', 'Transport', 'Entertainment', 
                        'Healthcare', 'Bills', 'Education', 'Others']
    if transaction['Category'] not in valid_categories:
        return False, f"Invalid category. Must be one of: {', '.join(valid_categories)}"
    
    # Validate payment method
    valid_methods = ['UPI', 'Credit Card', 'Debit Card', 'Cash', 'Net Banking']
    if transaction['Payment_Method'] not in valid_methods:
        return False, f"Invalid payment method. Must be one of: {', '.join(valid_methods)}"
    
    # Validate transaction type
    if transaction['Transaction_Type'] not in ['Debit', 'Credit']:
        return False, "Transaction type must be 'Debit' or 'Credit'."
    
    return True, ""


# ============================================================================
# DATA FILTERING
# ============================================================================

def filter_data(df: pd.DataFrame, 
                start_date: Optional[datetime] = None,
                end_date: Optional[datetime] = None,
                categories: Optional[List[str]] = None,
                payment_methods: Optional[List[str]] = None,
                search_text: Optional[str] = None) -> pd.DataFrame:
    """
    Filter DataFrame based on various criteria.
    
    Args:
        df: DataFrame to filter
        start_date: Filter start date (inclusive)
        end_date: Filter end date (inclusive)
        categories: List of categories to include
        payment_methods: List of payment methods to include
        search_text: Text to search in descriptions
        
    Returns:
        Filtered DataFrame
    """
    filtered = df.copy()
    
    if start_date:
        filtered = filtered[filtered['Date'] >= pd.Timestamp(start_date)]
    
    if end_date:
        filtered = filtered[filtered['Date'] <= pd.Timestamp(end_date)]
    
    if categories:
        filtered = filtered[filtered['Category'].isin(categories)]
    
    if payment_methods:
        filtered = filtered[filtered['Payment_Method'].isin(payment_methods)]
    
    if search_text:
        filtered = filtered[
            filtered['Description'].str.contains(search_text, case=False, na=False)
        ]
    
    return filtered.reset_index(drop=True)


# ============================================================================
# AGGREGATION FUNCTIONS
# ============================================================================

def calculate_category_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate total expenses by category.
    
    Args:
        df: Filtered DataFrame (expenses only)
        
    Returns:
        DataFrame with Category and Total_Amount columns
    """
    expenses = df[df['Transaction_Type'] == 'Debit']
    if len(expenses) == 0:
        return pd.DataFrame(columns=['Category', 'Total_Amount', 'Transaction_Count', 'Avg_Amount'])
    
    grouped = expenses.groupby('Category').agg(
        Total_Amount=('Amount', 'sum'),
        Transaction_Count=('Amount', 'count'),
        Avg_Amount=('Amount', 'mean')
    ).reset_index()
    
    grouped['Total_Amount'] = grouped['Total_Amount'].round(2)
    grouped['Avg_Amount'] = grouped['Avg_Amount'].round(2)
    grouped = grouped.sort_values('Total_Amount', ascending=False)
    
    return grouped


def calculate_monthly_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate monthly expenses.
    
    Args:
        df: Filtered DataFrame (expenses only)
        
    Returns:
        DataFrame with YearMonth and Total_Amount columns
    """
    expenses = df[df['Transaction_Type'] == 'Debit'].copy()
    if len(expenses) == 0:
        return pd.DataFrame(columns=['YearMonth', 'Total_Amount', 'Transaction_Count'])
    
    expenses['YearMonth'] = expenses['Date'].dt.to_period('M')
    grouped = expenses.groupby('YearMonth').agg(
        Total_Amount=('Amount', 'sum'),
        Transaction_Count=('Amount', 'count')
    ).reset_index()
    
    grouped['YearMonth'] = grouped['YearMonth'].astype(str)
    grouped['Total_Amount'] = grouped['Total_Amount'].round(2)
    grouped = grouped.sort_values('YearMonth')
    
    return grouped


def calculate_daily_expenses(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate daily expenses.
    
    Args:
        df: Filtered DataFrame (expenses only)
        
    Returns:
        DataFrame with Date and Total_Amount columns
    """
    expenses = df[df['Transaction_Type'] == 'Debit'].copy()
    if len(expenses) == 0:
        return pd.DataFrame(columns=['Date', 'Total_Amount', 'Transaction_Count'])
    
    expenses['Date_Only'] = expenses['Date'].dt.date
    grouped = expenses.groupby('Date_Only').agg(
        Total_Amount=('Amount', 'sum'),
        Transaction_Count=('Amount', 'count')
    ).reset_index()
    
    grouped = grouped.rename(columns={'Date_Only': 'Date'})
    grouped['Total_Amount'] = grouped['Total_Amount'].round(2)
    grouped = grouped.sort_values('Date')
    
    return grouped


def calculate_payment_method_distribution(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate expenses by payment method.
    
    Args:
        df: Filtered DataFrame (expenses only)
        
    Returns:
        DataFrame with Payment_Method and Total_Amount columns
    """
    expenses = df[df['Transaction_Type'] == 'Debit']
    if len(expenses) == 0:
        return pd.DataFrame(columns=['Payment_Method', 'Total_Amount', 'Transaction_Count'])
    
    grouped = expenses.groupby('Payment_Method').agg(
        Total_Amount=('Amount', 'sum'),
        Transaction_Count=('Amount', 'count')
    ).reset_index()
    
    grouped['Total_Amount'] = grouped['Total_Amount'].round(2)
    grouped = grouped.sort_values('Total_Amount', ascending=False)
    
    return grouped


# ============================================================================
# STATISTICAL ANALYSIS & ANOMALY DETECTION
# ============================================================================

def detect_anomalies(df: pd.DataFrame, 
                     threshold: float = 2.5,
                     min_transactions: int = 3) -> pd.DataFrame:
    """
    Detect unusual transactions using Z-score method per category.
    
    Args:
        df: DataFrame with expenses
        threshold: Z-score threshold for anomaly detection (default 2.5)
        min_transactions: Minimum transactions needed in category for detection
        
    Returns:
        DataFrame of anomalous transactions with explanation
    """
    expenses = df[df['Transaction_Type'] == 'Debit'].copy()
    if len(expenses) == 0:
        return pd.DataFrame()
    
    anomalies = []
    
    for category in expenses['Category'].unique():
        cat_data = expenses[expenses['Category'] == category]
        
        if len(cat_data) < min_transactions:
            continue
        
        mean_amt = cat_data['Amount'].mean()
        std_amt = cat_data['Amount'].std()
        
        if std_amt == 0:
            continue
        
        # Calculate Z-scores
        cat_data = cat_data.copy()
        cat_data['Z_Score'] = ((cat_data['Amount'] - mean_amt) / std_amt).round(2)
        cat_data['Category_Mean'] = round(mean_amt, 2)
        cat_data['Category_Std'] = round(std_amt, 2)
        
        # Flag anomalies
        cat_anomalies = cat_data[cat_data['Z_Score'] > threshold].copy()
        
        for _, row in cat_anomalies.iterrows():
            anomalies.append({
                'Transaction_ID': row['Transaction_ID'],
                'Date': row['Date'],
                'Category': row['Category'],
                'Description': row['Description'],
                'Amount': row['Amount'],
                'Payment_Method': row['Payment_Method'],
                'Z_Score': row['Z_Score'],
                'Category_Mean': row['Category_Mean'],
                'Category_Std': row['Category_Std'],
                'Explanation': (
                    f"This {row['Category']} expense of Rs.{row['Amount']:,.2f} is "
                    f"{row['Z_Score']} standard deviations above the category average "
                    f"(Rs.{row['Category_Mean']:,.2f}). Typical range: "
                    f"Rs.{max(0, row['Category_Mean'] - 2*row['Category_Std']):,.2f} - "
                    f"Rs.{row['Category_Mean'] + 2*row['Category_Std']:,.2f}."
                )
            })
    
    return pd.DataFrame(anomalies).sort_values('Z_Score', ascending=False) if anomalies else pd.DataFrame()


def get_category_stats(df: pd.DataFrame, category: str) -> Dict[str, float]:
    """
    Get statistical summary for a specific category.
    
    Args:
        df: Expense DataFrame
        category: Category name
        
    Returns:
        Dictionary with mean, std, min, max, count
    """
    cat_data = df[(df['Transaction_Type'] == 'Debit') & (df['Category'] == category)]['Amount']
    
    if len(cat_data) == 0:
        return {'mean': 0, 'std': 0, 'min': 0, 'max': 0, 'count': 0}
    
    return {
        'mean': round(cat_data.mean(), 2),
        'std': round(cat_data.std(), 2),
        'min': round(cat_data.min(), 2),
        'max': round(cat_data.max(), 2),
        'count': len(cat_data)
    }


# ============================================================================
# MONTH-OVER-MONTH COMPARISON
# ============================================================================

def compare_monthly_spending(df: pd.DataFrame) -> pd.DataFrame:
    """
    Compare current month vs previous month spending by category.
    
    Args:
        df: Expense DataFrame
        
    Returns:
        DataFrame with comparison metrics
    """
    expenses = df[df['Transaction_Type'] == 'Debit'].copy()
    if len(expenses) == 0:
        return pd.DataFrame()
    
    expenses['YearMonth'] = expenses['Date'].dt.to_period('M')
    
    # Get available months
    months = sorted(expenses['YearMonth'].unique())
    if len(months) < 2:
        return pd.DataFrame()
    
    current_month = months[-1]
    previous_month = months[-2]
    
    current_data = expenses[expenses['YearMonth'] == current_month]
    previous_data = expenses[expenses['YearMonth'] == previous_month]
    
    # Aggregate by category
    current_cat = current_data.groupby('Category')['Amount'].sum().reset_index()
    current_cat.columns = ['Category', 'Current_Month_Amount']
    
    previous_cat = previous_data.groupby('Category')['Amount'].sum().reset_index()
    previous_cat.columns = ['Category', 'Previous_Month_Amount']
    
    # Merge
    comparison = pd.merge(current_cat, previous_cat, on='Category', how='outer').fillna(0)
    
    # Calculate changes
    comparison['Absolute_Change'] = (comparison['Current_Month_Amount'] - 
                                      comparison['Previous_Month_Amount']).round(2)
    
    def calc_pct_change(row):
        if row['Previous_Month_Amount'] == 0:
            return 'N/A (New Category)' if row['Current_Month_Amount'] > 0 else '0%'
        pct = ((row['Current_Month_Amount'] - row['Previous_Month_Amount']) / 
               row['Previous_Month_Amount'] * 100)
        return f"{pct:+.1f}%"
    
    comparison['Percentage_Change'] = comparison.apply(calc_pct_change, axis=1)
    
    # Add trend indicator
    def get_trend(row):
        if row['Previous_Month_Amount'] == 0:
            return '🆕 New' if row['Current_Month_Amount'] > 0 else '—'
        diff = row['Current_Month_Amount'] - row['Previous_Month_Amount']
        if diff > 0:
            return '📈 Increased'
        elif diff < 0:
            return '📉 Decreased'
        return '➡️ Same'
    
    comparison['Trend'] = comparison.apply(get_trend, axis=1)
    
    # Sort by current month amount descending
    comparison = comparison.sort_values('Current_Month_Amount', ascending=False)
    
    # Round amounts
    comparison['Current_Month_Amount'] = comparison['Current_Month_Amount'].round(2)
    comparison['Previous_Month_Amount'] = comparison['Previous_Month_Amount'].round(2)
    
    return comparison


# ============================================================================
# SMART INSIGHTS GENERATION
# ============================================================================

def generate_insights(df: pd.DataFrame) -> List[Dict[str, str]]:
    """
    Generate smart spending insights based on actual data.
    
    Args:
        df: Full expense DataFrame
        
    Returns:
        List of insight dictionaries with type, title, description, and severity
    """
    insights = []
    expenses = df[df['Transaction_Type'] == 'Debit'].copy()
    
    if len(expenses) == 0:
        return [{'type': 'info', 'title': 'No Data', 
                 'description': 'Add transactions to see insights.', 'severity': 'low'}]
    
    # 1. Highest spending category
    cat_expenses = calculate_category_expenses(expenses)
    if len(cat_expenses) > 0:
        top_cat = cat_expenses.iloc[0]
        total_spent = cat_expenses['Total_Amount'].sum()
        pct = (top_cat['Total_Amount'] / total_spent * 100) if total_spent > 0 else 0
        
        insights.append({
            'type': 'category',
            'title': 'Highest Spending Category',
            'description': (
                f"Your highest spending category is **{top_cat['Category']}** "
                f"at Rs.{top_cat['Total_Amount']:,.2f} ({pct:.1f}% of total expenses) "
                f"across {top_cat['Transaction_Count']} transactions."
            ),
            'severity': 'medium'
        })
    
    # 2. Month-over-month changes
    comparison = compare_monthly_spending(expenses)
    if len(comparison) > 0:
        # Find categories with significant increases (>20%)
        significant_increases = comparison[
            comparison['Trend'] == '📈 Increased'
        ]
        
        for _, row in significant_increases.iterrows():
            try:
                pct_str = row['Percentage_Change'].replace('%', '').replace('+', '')
                pct_val = float(pct_str)
                if pct_val > 20 and row['Previous_Month_Amount'] > 0:
                    insights.append({
                        'type': 'trend',
                        'title': f'Spending Increase: {row["Category"]}',
                        'description': (
                            f"Your **{row['Category']}** expenses increased by "
                            f"**{row['Percentage_Change']}** "
                            f"(Rs.{row['Previous_Month_Amount']:,.2f} → "
                            f"Rs.{row['Current_Month_Amount']:,.2f})."
                        ),
                        'severity': 'high' if pct_val > 50 else 'medium'
                    })
            except:
                pass
    
    # 3. Unusual transactions
    anomalies = detect_anomalies(expenses)
    if len(anomalies) > 0:
        high_severity = anomalies[anomalies['Z_Score'] > 3.5]
        count = len(high_severity) if len(high_severity) > 0 else len(anomalies)
        
        insights.append({
            'type': 'anomaly',
            'title': 'Unusual Transactions Detected',
            'description': (
                f"Found **{count} unusually high transaction(s)** that are "
                f"significantly above your normal spending patterns. "
                f"Review these to ensure they're intentional."
            ),
            'severity': 'high'
        })
    
    # 4. Average daily spending
    daily = calculate_daily_expenses(expenses)
    if len(daily) > 0:
        avg_daily = daily['Total_Amount'].mean()
        max_daily = daily['Total_Amount'].max()
        max_date = daily.loc[daily['Total_Amount'].idxmax(), 'Date']
        
        insights.append({
            'type': 'pattern',
            'title': 'Daily Spending Pattern',
            'description': (
                f"Your average daily spending is **Rs.{avg_daily:,.2f}**. "
                f"Highest single-day spending was **Rs.{max_daily:,.2f}** on {max_date}."
            ),
            'severity': 'low'
        })
    
    # 5. Payment method insights
    pm_dist = calculate_payment_method_distribution(expenses)
    if len(pm_dist) > 0:
        top_method = pm_dist.iloc[0]
        total = pm_dist['Total_Amount'].sum()
        pct = (top_method['Total_Amount'] / total * 100) if total > 0 else 0
        
        insights.append({
            'type': 'payment',
            'title': 'Preferred Payment Method',
            'description': (
                f"You primarily use **{top_method['Payment_Method']}** for "
                f"{top_method['Transaction_Count']} transactions "
                f"(Rs.{top_method['Total_Amount']:,.2f}, {pct:.1f}% of spending)."
            ),
            'severity': 'low'
        })
    
    # 6. Weekend vs weekday spending (if enough data)
    expenses['DayOfWeek'] = expenses['Date'].dt.dayofweek
    expenses['IsWeekend'] = expenses['DayOfWeek'] >= 5
    
    weekend_avg = expenses[expenses['IsWeekend']]['Amount'].mean()
    weekday_avg = expenses[~expenses['IsWeekend']]['Amount'].mean()
    
    if not np.isnan(weekend_avg) and not np.isnan(weekday_avg) and weekday_avg > 0:
        diff_pct = ((weekend_avg - weekday_avg) / weekday_avg * 100)
        if abs(diff_pct) > 15:
            direction = "higher" if diff_pct > 0 else "lower"
            insights.append({
                'type': 'pattern',
                'title': 'Weekend vs Weekday Spending',
                'description': (
                    f"Your weekend spending is **{abs(diff_pct):.0f}% {direction}** "
                    f"than weekdays (Weekend avg: Rs.{weekend_avg:,.2f}, "
                    f"Weekday avg: Rs.{weekday_avg:,.2f})."
                ),
                'severity': 'medium' if abs(diff_pct) > 30 else 'low'
            })
    
    # 7. Savings opportunities
    if len(cat_expenses) > 2:
        # Check if top category is disproportionately high
        top_pct = (cat_expenses.iloc[0]['Total_Amount'] / cat_expenses['Total_Amount'].sum() * 100)
        if top_pct > 40:
            insights.append({
                'type': 'savings',
                'title': 'Potential Savings Opportunity',
                'description': (
                    f"Your **{cat_expenses.iloc[0]['Category']}** category represents "
                    f"**{top_pct:.0f}%** of all expenses. Consider setting a monthly "
                    f"budget for this category to control overspending."
                ),
                'severity': 'medium'
            })
    
    # 8. Monthly budget tracking
    monthly = calculate_monthly_expenses(expenses)
    if len(monthly) > 0:
        latest_month = monthly.iloc[-1]
        prev_months = monthly[:-1]
        if len(prev_months) > 0:
            avg_prev = prev_months['Total_Amount'].mean()
            current = latest_month['Total_Amount']
            diff_pct = ((current - avg_prev) / avg_prev * 100) if avg_prev > 0 else 0
            
            if diff_pct > 20:
                insights.append({
                    'type': 'budget',
                    'title': 'Monthly Spending Alert',
                    'description': (
                        f"This month's spending (**Rs.{current:,.2f}**) is "
                        f"**{diff_pct:.0f}% higher** than your {len(prev_months)}-month "
                        f"average (**Rs.{avg_prev:,.2f}**). Consider reviewing recent expenses."
                    ),
                    'severity': 'high'
                })
            elif diff_pct < -15:
                insights.append({
                    'type': 'budget',
                    'title': 'Good Budget Control',
                    'description': (
                        f"This month's spending (**Rs.{current:,.2f}**) is "
                        f"**{abs(diff_pct):.0f}% lower** than your average. "
                        f"Great job on controlling expenses!"
                    ),
                    'severity': 'low'
                })
    
    return insights


# ============================================================================
# DASHBOARD METRICS
# ============================================================================

def calculate_dashboard_metrics(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Calculate all dashboard metrics from actual data.
    
    Args:
        df: Full expense DataFrame
        
    Returns:
        Dictionary with all metrics
    """
    expenses = df[df['Transaction_Type'] == 'Debit']
    credits = df[df['Transaction_Type'] == 'Credit']
    
    # Current month
    now = pd.Timestamp.now()
    current_month_start = pd.Timestamp(now.year, now.month, 1)
    if now.month == 12:
        next_month_start = pd.Timestamp(now.year + 1, 1, 1)
    else:
        next_month_start = pd.Timestamp(now.year, now.month + 1, 1)
    
    current_month_expenses = expenses[
        (expenses['Date'] >= current_month_start) & 
        (expenses['Date'] < next_month_start)
    ]
    
    # Previous month
    if now.month == 1:
        prev_month_start = pd.Timestamp(now.year - 1, 12, 1)
        prev_month_end = pd.Timestamp(now.year, 1, 1)
    else:
        prev_month_start = pd.Timestamp(now.year, now.month - 1, 1)
        prev_month_end = current_month_start
    
    prev_month_expenses = expenses[
        (expenses['Date'] >= prev_month_start) & 
        (expenses['Date'] < prev_month_end)
    ]
    
    # Metrics
    total_expenses = expenses['Amount'].sum()
    current_month_total = current_month_expenses['Amount'].sum()
    prev_month_total = prev_month_expenses['Amount'].sum()
    
    # Average daily spending (based on days with transactions in current month)
    if len(current_month_expenses) > 0:
        daily_avg = current_month_expenses.groupby(current_month_expenses['Date'].dt.date)['Amount'].sum().mean()
    else:
        daily_avg = 0
    
    # Highest spending category
    cat_expenses = calculate_category_expenses(expenses)
    highest_category = cat_expenses.iloc[0]['Category'] if len(cat_expenses) > 0 else 'N/A'
    highest_category_amount = cat_expenses.iloc[0]['Total_Amount'] if len(cat_expenses) > 0 else 0
    
    # Total transactions
    total_transactions = len(expenses)
    
    # Most expensive transaction
    most_expensive = expenses.loc[expenses['Amount'].idxmax()] if len(expenses) > 0 else None
    
    # Month-over-month change
    mom_change = 0
    mom_change_pct = 0
    if prev_month_total > 0:
        mom_change = current_month_total - prev_month_total
        mom_change_pct = (mom_change / prev_month_total) * 100
    elif current_month_total > 0:
        mom_change_pct = 100  # New spending
    
    return {
        'total_expenses': round(total_expenses, 2),
        'current_month_total': round(current_month_total, 2),
        'previous_month_total': round(prev_month_total, 2),
        'monthly_change': round(mom_change, 2),
        'monthly_change_pct': round(mom_change_pct, 1),
        'average_daily_spending': round(daily_avg, 2),
        'highest_category': highest_category,
        'highest_category_amount': round(highest_category_amount, 2),
        'total_transactions': total_transactions,
        'most_expensive_transaction': {
            'amount': round(most_expensive['Amount'], 2) if most_expensive is not None else 0,
            'category': most_expensive['Category'] if most_expensive is not None else 'N/A',
            'description': most_expensive['Description'] if most_expensive is not None else 'N/A',
            'date': most_expensive['Date'].strftime('%Y-%m-%d') if most_expensive is not None else 'N/A'
        },
        'total_credits': round(credits['Amount'].sum(), 2),
        'net_spending': round(total_expenses - credits['Amount'].sum(), 2)
    }


# ============================================================================
# CSV UPLOAD VALIDATION
# ============================================================================

REQUIRED_COLUMNS = ['Transaction_ID', 'Date', 'Category', 'Description', 
                    'Amount', 'Payment_Method', 'Transaction_Type']

VALID_CATEGORIES = ['Food', 'Shopping', 'Transport', 'Entertainment', 
                    'Healthcare', 'Bills', 'Education', 'Others']

VALID_PAYMENT_METHODS = ['UPI', 'Credit Card', 'Debit Card', 'Cash', 'Net Banking']

VALID_TRANSACTION_TYPES = ['Debit', 'Credit']


def validate_uploaded_csv(df: pd.DataFrame) -> Tuple[bool, List[str], pd.DataFrame]:
    """
    Validate uploaded CSV file.
    
    Args:
        df: Uploaded DataFrame
        
    Returns:
        Tuple of (is_valid, error_messages, cleaned_dataframe)
    """
    errors = []
    cleaned_df = df.copy()
    
    # Check required columns
    missing_cols = set(REQUIRED_COLUMNS) - set(df.columns)
    if missing_cols:
        errors.append(f"Missing required columns: {', '.join(missing_cols)}")
        return False, errors, pd.DataFrame()
    
    # Check for empty dataframe
    if len(df) == 0:
        errors.append("CSV file is empty.")
        return False, errors, pd.DataFrame()
    
    # Validate and clean each column
    # Date
    cleaned_df['Date'] = pd.to_datetime(cleaned_df['Date'], errors='coerce')
    invalid_dates = cleaned_df['Date'].isna().sum()
    if invalid_dates > 0:
        errors.append(f"Found {invalid_dates} invalid date(s). These rows will be skipped.")
        cleaned_df = cleaned_df.dropna(subset=['Date'])
    
    # Amount
    cleaned_df['Amount'] = pd.to_numeric(cleaned_df['Amount'], errors='coerce')
    invalid_amounts = cleaned_df['Amount'].isna().sum()
    if invalid_amounts > 0:
        errors.append(f"Found {invalid_amounts} invalid amount(s). These rows will be skipped.")
        cleaned_df = cleaned_df.dropna(subset=['Amount'])
    
    # Negative amounts
    negative_amounts = (cleaned_df['Amount'] < 0).sum()
    if negative_amounts > 0:
        errors.append(f"Found {negative_amounts} negative amount(s). Converted to positive.")
        cleaned_df['Amount'] = cleaned_df['Amount'].abs()
    
    # Category
    invalid_cats = ~cleaned_df['Category'].isin(VALID_CATEGORIES)
    if invalid_cats.any():
        invalid_count = invalid_cats.sum()
        errors.append(f"Found {invalid_count} invalid category(ies). Valid categories: {', '.join(VALID_CATEGORIES)}")
        # Map common variations
        cat_mapping = {
            'food': 'Food', 'shopping': 'Shopping', 'transport': 'Transport',
            'entertainment': 'Entertainment', 'healthcare': 'Healthcare',
            'bills': 'Bills', 'education': 'Education', 'others': 'Others',
            'other': 'Others', 'misc': 'Others'
        }
        cleaned_df['Category'] = cleaned_df['Category'].str.strip().str.lower().map(
            lambda x: cat_mapping.get(x, x)
        )
        # Final validation
        still_invalid = ~cleaned_df['Category'].isin(VALID_CATEGORIES)
        if still_invalid.any():
            errors.append(f"{still_invalid.sum()} rows have unfixable categories. Removing them.")
            cleaned_df = cleaned_df[~still_invalid]
    
    # Payment Method
    invalid_pm = ~cleaned_df['Payment_Method'].isin(VALID_PAYMENT_METHODS)
    if invalid_pm.any():
        invalid_count = invalid_pm.sum()
        errors.append(f"Found {invalid_count} invalid payment method(s). Valid: {', '.join(VALID_PAYMENT_METHODS)}")
        pm_mapping = {
            'upi': 'UPI', 'credit card': 'Credit Card', 'credit': 'Credit Card',
            'debit card': 'Debit Card', 'debit': 'Debit Card',
            'cash': 'Cash', 'net banking': 'Net Banking', 'netbanking': 'Net Banking'
        }
        cleaned_df['Payment_Method'] = cleaned_df['Payment_Method'].str.strip().str.lower().map(
            lambda x: pm_mapping.get(x, x)
        )
        still_invalid = ~cleaned_df['Payment_Method'].isin(VALID_PAYMENT_METHODS)
        if still_invalid.any():
            errors.append(f"{still_invalid.sum()} rows have unfixable payment methods. Removing them.")
            cleaned_df = cleaned_df[~still_invalid]
    
    # Transaction Type
    invalid_tt = ~cleaned_df['Transaction_Type'].isin(VALID_TRANSACTION_TYPES)
    if invalid_tt.any():
        invalid_count = invalid_tt.sum()
        errors.append(f"Found {invalid_count} invalid transaction type(s). Valid: {', '.join(VALID_TRANSACTION_TYPES)}")
        tt_mapping = {'debit': 'Debit', 'credit': 'Credit', 'expense': 'Debit', 'income': 'Credit'}
        cleaned_df['Transaction_Type'] = cleaned_df['Transaction_Type'].str.strip().str.lower().map(
            lambda x: tt_mapping.get(x, x)
        )
        still_invalid = ~cleaned_df['Transaction_Type'].isin(VALID_TRANSACTION_TYPES)
        if still_invalid.any():
            errors.append(f"{still_invalid.sum()} rows have unfixable transaction types. Removing them.")
            cleaned_df = cleaned_df[~still_invalid]
    
    # Description - fill missing
    cleaned_df['Description'] = cleaned_df['Description'].fillna('No description').astype(str)
    
    # Transaction_ID - ensure unique
    if cleaned_df['Transaction_ID'].duplicated().any():
        errors.append("Duplicate Transaction_IDs found. Generating new IDs.")
        cleaned_df['Transaction_ID'] = [f"TXN{i+1:06d}" for i in range(len(cleaned_df))]
    
    # Reset index
    cleaned_df = cleaned_df.reset_index(drop=True)
    
    is_valid = len(cleaned_df) > 0
    
    if not is_valid:
        errors.append("No valid rows remaining after cleaning.")
    
    return is_valid, errors, cleaned_df[REQUIRED_COLUMNS]


# ============================================================================
# EXPORT FUNCTIONS
# ============================================================================

def export_to_csv(df: pd.DataFrame, filepath: str) -> bool:
    """Export DataFrame to CSV."""
    try:
        export_df = df.copy()
        if 'Date' in export_df.columns:
            export_df['Date'] = pd.to_datetime(export_df['Date']).dt.strftime('%Y-%m-%d')
        export_df.to_csv(filepath, index=False)
        return True
    except Exception as e:
        print(f"Export error: {e}")
        return False


if __name__ == '__main__':
    # Test with generated data
    df = load_data('expenses.csv')
    if len(df) > 0:
        print("Testing analytics functions...")
        print("\nDashboard Metrics:")
        metrics = calculate_dashboard_metrics(df)
        for k, v in metrics.items():
            print(f"  {k}: {v}")
        
        print("\nCategory Expenses:")
        print(calculate_category_expenses(df))
        
        print("\nMonthly Comparison:")
        print(compare_monthly_spending(df))
        
        print("\nAnomalies:")
        anomalies = detect_anomalies(df)
        if len(anomalies) > 0:
            print(anomalies[['Transaction_ID', 'Category', 'Amount', 'Z_Score', 'Explanation']])
        else:
            print("No anomalies detected.")
        
        print("\nInsights:")
        insights = generate_insights(df)
        for insight in insights:
            print(f"  [{insight['severity'].upper()}] {insight['title']}: {insight['description']}")
    else:
        print("No data found. Run generate_data.py first.")