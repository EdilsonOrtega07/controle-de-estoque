import sys
import os

# Add project root to path
sys.path.insert(0, os.getcwd())

from app.data.database import Database

def verify_data():
    db = Database()
    
    print("--- Verifying Chart Data ---")
    
    # 1. Annual Data
    annual = db.get_annual_movements()
    print(f"Annual Data (Len: {len(annual)}): {annual}")
    if len(annual) != 12:
        print("ERROR: Annual data should have 12 items.")
    
    # 2. Monthly Data (Weeks)
    monthly = db.get_monthly_movements_by_week()
    print(f"Monthly Data (Len: {len(monthly)}): {monthly}")
    if len(monthly) != 5:
        print("ERROR: Monthly data should have 5 items.")
        
    # 3. Weekly Data (Days)
    weekly = db.get_weekly_movements_by_day()
    print(f"Weekly Data (Len: {len(weekly)}): {weekly}")
    if len(weekly) != 7:
        print("ERROR: Weekly data should have 7 items.")

if __name__ == "__main__":
    verify_data()
