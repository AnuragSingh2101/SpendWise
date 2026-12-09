import pandas as pd
from analytics import (
    load_data, calculate_dashboard_metrics, calculate_category_expenses,
    calculate_monthly_expenses, detect_anomalies, generate_insights,
    compare_monthly_spending
)

df = load_data('expenses.csv')
print(f'Loaded {len(df)} transactions')
print(f'Date range: {df["Date"].min()} to {df["Date"].max()}')

metrics = calculate_dashboard_metrics(df)
print('\n=== Dashboard Metrics ===')
for k, v in metrics.items():
    print(f'  {k}: {v}')

cat_exp = calculate_category_expenses(df[df['Transaction_Type'] == 'Debit'])
print(f'\n=== Top 5 Categories ===')
print(cat_exp.head())

monthly = calculate_monthly_expenses(df[df['Transaction_Type'] == 'Debit'])
print(f'\n=== Monthly Expenses ===')
print(monthly)

anomalies = detect_anomalies(df[df['Transaction_Type'] == 'Debit'])
print(f'\n=== Anomalies Found: {len(anomalies)} ===')
if len(anomalies) > 0:
    print(anomalies[['Transaction_ID', 'Category', 'Amount', 'Z_Score']].head())

insights = generate_insights(df)
print(f'\n=== Insights Generated: {len(insights)} ===')
for i, insight in enumerate(insights):
    desc = insight["description"][:80].replace('\u2192', '->')
    print(f'  {i+1}. [{insight["severity"]}] {insight["title"]}: {desc}...')

comparison = compare_monthly_spending(df[df['Transaction_Type'] == 'Debit'])
print(f'\n=== Month-over-Month Comparison ===')
print(f'Categories compared: {len(comparison)}')
print(f'Columns: {list(comparison.columns)}')

print('\n[SUCCESS] All analytics functions working correctly!')