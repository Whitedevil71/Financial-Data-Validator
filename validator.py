# Step 1: Zaroori libraries ko bulana
import pandas as pd
from datetime import datetime

# Step 2: Ek function banana jo saara kaam karega
def check_data(file_name):
    print("--- Financial Data Checker ---")

    # Step 3: CSV file ko padhna
    try:
        # `dayfirst=False` date format ko samajhne mein madad karta hai
        data = pd.read_csv(file_name)
        print(f"File '{file_name}' successfully loaded. Starting checks...\n")
    except FileNotFoundError:
        print(f"ERROR: File '{file_name}' not found! Make sure it's in the same folder.")
        return

    # Ek khaali list jisme hum saari galtiyaan daalenge
    errors_found = []

    # --- CHECK 1: Duplicate Transaction ID ---
    # Hum check kar rahe hain ki kaunsi TransactionID ek se zyada baar aayi hai
    duplicates = data[data.duplicated('TransactionID', keep=False)]
    if not duplicates.empty:
        for index, row in duplicates.iterrows():
            errors_found.append(f"-> DUPLICATE ERROR: TransactionID '{row['TransactionID']}' is repeated at row {index + 2}.")

    # --- CHECK 2: Missing Values ---
    # Hum check kar rahe hain ki 'Amount' kahin khaali toh nahi hai
    missing_amount = data[data['Amount'].isnull()]
    if not missing_amount.empty:
        for index, row in missing_amount.iterrows():
            errors_found.append(f"-> MISSING DATA ERROR: Amount is missing for TransactionID '{row['TransactionID']}' at row {index + 2}.")

    # --- CHECK 3: Future Date ---
    # Hum check kar rahe hain ki koi transaction future ki date ka toh nahi hai
    # Pehle 'Date' column ko date format mein badalna hoga. 'coerce' galti aane par bhi aage badhne dega.
    data['Date'] = pd.to_datetime(data['Date'], errors='coerce')
    today = datetime.now()
    future_dates = data[(data['Date'] > today)]
    if not future_dates.empty:
        for index, row in future_dates.iterrows():
            errors_found.append(f"-> DATE ERROR: Transaction date '{row['Date'].date()}' is in the future for ID '{row['TransactionID']}' at row {index + 2}.")

    # --- CHECK 4: Invalid Expense Amount ---
    # Kharcha (expense) hamesha negative hona chahiye. Yahan hum check kar rahe hain.
    # Hum maan rahe hain ki 'Salary Advance' aur 'Reimbursement' ko chhodkar sab kharche hain
    expenses = data[~data['Description'].isin(['Salary Advance', 'Travel Reimbursement'])]
    invalid_expenses = expenses[expenses['Amount'] > 0]
    if not invalid_expenses.empty:
         for index, row in invalid_expenses.iterrows():
            errors_found.append(f"-> AMOUNT ERROR: Expense '{row['Description']}' has a positive amount at row {index + 2}.")

    # --- FINAL REPORT ---
    print("--- Validation Report ---")
    if not errors_found:
        print("\nCongratulations! No errors found in the data.")
    else:
        print(f"\nFound {len(set(errors_found))} unique issues:\n")
        # set() ka istemaal taaki duplicate error messages na dikhe
        for error in sorted(list(set(errors_found))):
            print(error)

    print("\n--- Report Finished ---")

# --- Program ko chalana ---
# Yeh line script ko run karegi jab aap ise chalaoge
if __name__ == "__main__":
    check_data('transactions.csv')