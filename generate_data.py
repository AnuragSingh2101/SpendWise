"""
SpendWise - Synthetic Data Generator
Generates realistic Indian expense data for demonstration purposes.
All data is SYNTHETIC and for demonstration only.
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set seeds for reproducibility
np.random.seed(42)
random.seed(42)

# Configuration
NUM_TRANSACTIONS = 1000
NUM_MONTHS = 6
END_DATE = datetime(2025, 6, 30)
START_DATE = END_DATE - timedelta(days=30 * NUM_MONTHS)

# Categories with typical spending patterns (mean, std_dev in INR)
CATEGORIES = {
    'Food': {'mean': 350, 'std': 200, 'descriptions': [
        'Lunch at office canteen', 'Dinner with friends', 'Grocery shopping',
        'Coffee and snacks', 'Food delivery - Swiggy', 'Food delivery - Zomato',
        'Weekend brunch', 'Street food', 'Restaurant dinner', 'Meal prep supplies'
    ]},
    'Shopping': {'mean': 1500, 'std': 2000, 'descriptions': [
        'Amazon purchase', 'Flipkart order', 'Clothing - Myntra', 'Electronics',
        'Home decor', 'Books', 'Gift for friend', 'Skincare products',
        'Shoes', 'Accessories', 'Festival shopping', 'Sale purchase'
    ]},
    'Transport': {'mean': 150, 'std': 100, 'descriptions': [
        'Uber ride', 'Auto rickshaw', 'Metro card recharge', 'Bus pass',
        'Fuel - petrol', 'Fuel - diesel', 'Bike service', 'Cab to airport',
        'Local train pass', 'Rapido ride', 'Ola ride'
    ]},
    'Entertainment': {'mean': 800, 'std': 600, 'descriptions': [
        'Movie tickets', 'Netflix subscription', 'Spotify Premium',
        'Gaming - Steam purchase', 'Concert tickets', 'Amusement park',
        'Bowling', 'Streaming rental', 'Event tickets', 'Comedy show'
    ]},
    'Healthcare': {'mean': 1200, 'std': 1500, 'descriptions': [
        'Doctor consultation', 'Pharmacy - medicines', 'Diagnostic tests',
        'Dental checkup', 'Eye checkup', 'Physiotherapy', 'Health checkup',
        'Vitamins and supplements', 'Emergency room visit', 'Therapy session'
    ]},
    'Bills': {'mean': 2500, 'std': 1000, 'descriptions': [
        'Electricity bill', 'Water bill', 'Internet - broadband',
        'Mobile recharge - Jio', 'Mobile recharge - Airtel',
        'Gas cylinder', 'DTH recharge', 'Insurance premium',
        'Credit card bill', 'Loan EMI', 'Society maintenance'
    ]},
    'Education': {'mean': 3000, 'std': 4000, 'descriptions': [
        'Online course - Coursera', 'Udemy course', 'Book purchase',
        'Certification exam fee', 'Workshop registration',
        'Language learning app', 'Professional certification',
        'University fees', 'Study material', 'Skill development course'
    ]},
    'Others': {'mean': 500, 'std': 800, 'descriptions': [
        'Donation', 'Gift', 'Repairs', 'Salon - haircut',
        'Salon - spa', 'Pet care', 'Plant purchase',
        'Household items', 'Emergency expense', 'Miscellaneous'
    ]}
}

PAYMENT_METHODS = ['UPI', 'Credit Card', 'Debit Card', 'Cash', 'Net Banking']
PAYMENT_WEIGHTS = [0.45, 0.20, 0.15, 0.15, 0.05]  # UPI dominant in India

TRANSACTION_TYPES = ['Debit', 'Credit']
TYPE_WEIGHTS = [0.95, 0.05]  # Mostly expenses, occasional refunds/cashback


def generate_transaction_id(index: int) -> str:
    """Generate unique transaction ID."""
    return f"TXN{index:06d}"


def generate_random_date() -> datetime:
    """Generate a random date within the 6-month range."""
    days_range = (END_DATE - START_DATE).days
    random_days = random.randint(0, days_range)
    return START_DATE + timedelta(days=random_days)


def generate_amount(category: str, is_anomaly: bool = False) -> float:
    """Generate realistic amount for a category, optionally as anomaly."""
    config = CATEGORIES[category]
    base_amount = np.random.normal(config['mean'], config['std'])
    
    # Ensure positive amount
    base_amount = max(base_amount, config['mean'] * 0.1)
    
    if is_anomaly:
        # Anomaly: 3-8x the normal amount
        multiplier = random.uniform(3.0, 8.0)
        base_amount *= multiplier
    
    # Round to 2 decimal places (paise)
    return round(base_amount, 2)


def generate_description(category: str) -> str:
    """Generate realistic transaction description."""
    return random.choice(CATEGORIES[category]['descriptions'])


def should_be_anomaly() -> bool:
    """Determine if a transaction should be an anomaly (~3% chance)."""
    return random.random() < 0.03


def generate_dataset() -> pd.DataFrame:
    """Generate complete synthetic expense dataset."""
    print(f"Generating {NUM_TRANSACTIONS} synthetic transactions...")
    print(f"Date range: {START_DATE.strftime('%Y-%m-%d')} to {END_DATE.strftime('%Y-%m-%d')}")
    print("Note: All data is SYNTHETIC and for demonstration purposes only.\n")
    
    transactions = []
    category_counts = {cat: 0 for cat in CATEGORIES.keys()}
    
    for i in range(NUM_TRANSACTIONS):
        # Select category with realistic distribution
        # Food, Transport, Bills are more frequent
        category_weights = {
            'Food': 0.25,
            'Shopping': 0.15,
            'Transport': 0.20,
            'Entertainment': 0.10,
            'Healthcare': 0.08,
            'Bills': 0.12,
            'Education': 0.05,
            'Others': 0.05
        }
        
        category = random.choices(
            list(category_weights.keys()),
            weights=list(category_weights.values())
        )[0]
        
        category_counts[category] += 1
        
        # Generate transaction
        is_anomaly = should_be_anomaly()
        date = generate_random_date()
        
        transaction = {
            'Transaction_ID': generate_transaction_id(i + 1),
            'Date': date.strftime('%Y-%m-%d'),
            'Category': category,
            'Description': generate_description(category),
            'Amount': generate_amount(category, is_anomaly),
            'Payment_Method': random.choices(PAYMENT_METHODS, weights=PAYMENT_WEIGHTS)[0],
            'Transaction_Type': random.choices(TRANSACTION_TYPES, weights=TYPE_WEIGHTS)[0],
            'Is_Anomaly': is_anomaly  # Hidden column for validation
        }
        
        transactions.append(transaction)
    
    df = pd.DataFrame(transactions)
    
    # Sort by date
    df['Date'] = pd.to_datetime(df['Date'])
    df = df.sort_values('Date').reset_index(drop=True)
    df['Date'] = df['Date'].dt.strftime('%Y-%m-%d')
    
    # Print category distribution
    print("Category Distribution:")
    for cat, count in category_counts.items():
        pct = (count / NUM_TRANSACTIONS) * 100
        print(f"  {cat}: {count} ({pct:.1f}%)")
    
    anomaly_count = df['Is_Anomaly'].sum()
    print(f"\nAnomalies injected: {anomaly_count} ({anomaly_count/NUM_TRANSACTIONS*100:.1f}%)")
    
    return df


def save_dataset(df: pd.DataFrame, filepath: str = 'expenses.csv') -> None:
    """Save dataset to CSV (without the Is_Anomaly column for realism)."""
    # Drop the internal anomaly flag before saving
    save_df = df.drop(columns=['Is_Anomaly'])
    save_df.to_csv(filepath, index=False)
    print(f"\nDataset saved to {filepath}")
    print(f"Total transactions: {len(save_df)}")
    print(f"Date range: {save_df['Date'].min()} to {save_df['Date'].max()}")
    print(f"Total amount: Rs.{save_df['Amount'].sum():,.2f}")


def load_dataset(filepath: str = 'expenses.csv') -> pd.DataFrame:
    """Load dataset from CSV."""
    df = pd.read_csv(filepath)
    df['Date'] = pd.to_datetime(df['Date'])
    return df


def main():
    """Main function to generate and save dataset."""
    print("=" * 60)
    print("SpendWise - Synthetic Data Generator")
    print("=" * 60)
    print("Generating SYNTHETIC demonstration data only.")
    print("This data does not represent real financial transactions.\n")
    
    df = generate_dataset()
    save_dataset(df)
    
    print("\n" + "=" * 60)
    print("Data generation complete!")
    print("=" * 60)


if __name__ == '__main__':
    main()