import sys
import os
import sqlite3

# Add project root to path
sys.path.insert(0, os.getcwd())

from app.data.database import Database

def test_history_persistence():
    # Use a temporary database file
    db_file = "test_history.db"
    if os.path.exists(db_file):
        os.remove(db_file)
        
    db = Database(db_file)
    
    # Register a user
    db.register_user("admin", "admin")
    user_id = 1
    
    # Add a product
    print("Adding product 'Test Product'...")
    db.add_product("Test Product", "Desc", 100, 10.0, "Geral", user_id)
    
    # Get product ID
    products = db.get_all_products("Test Product")
    product_id = products[0][0]
    print(f"Product ID: {product_id}")
    
    # Register exit
    print("Registering exit of 5 items...")
    db.register_exit(product_id, 5, user_id)
    
    # Delete product
    print("Deleting product...")
    db.delete_product(product_id, user_id)
    
    # Check history
    print("Checking history...")
    history = db.get_history()
    
    # History items: (timestamp, product_name, type, quantity, username)
    found_deletion = False
    found_exit = False
    found_entry = False
    
    for item in history:
        timestamp, name, type_, qty, username = item
        print(f"History Item: Type={type_}, Name={name}, Qty={qty}")
        
        if name != "Test Product":
            print(f"FAILURE: Name mismatch! Expected 'Test Product', got '{name}'")
            return False
            
        if type_ == 'EXCLUSAO':
            found_deletion = True
        elif type_ == 'SAIDA':
            found_exit = True
        elif 'ENTRADA' in type_:
            found_entry = True
            
    if found_deletion and found_exit and found_entry:
        print("SUCCESS: All actions recorded with correct product name after deletion.")
        return True
    else:
        print("FAILURE: Missing history records.")
        return False

if __name__ == "__main__":
    try:
        if test_history_persistence():
            print("Test Passed!")
            sys.exit(0)
        else:
            print("Test Failed!")
            sys.exit(1)
    finally:
        if os.path.exists("test_history.db"):
            try:
                os.remove("test_history.db")
            except:
                pass
