# Financial Data Validation Tool

This is a simple Python script designed to automate the process of validating financial transaction data from a CSV file. It checks for common data integrity issues and generates a summary report of all findings. This tool is intended to mimic the initial data quality check performed in audit and consulting tasks.

---

### Features
- **Reads data** from a CSV file using the `pandas` library.
- **Checks for Duplicates:** Identifies transactions with the same TransactionID.
- **Checks for Missing Values:** Finds rows where critical data (like 'Amount') is missing.
- **Validates Business Rules:**
    - Checks for transaction dates that are in the future.
    - Checks for expenses that have an incorrect positive amount.
- **Generates a Report:** Prints a clean, readable summary of all errors found in the terminal.

---

### How to Run

1.  **Prerequisites:** Make sure you have Python and `pandas` installed.
    ```bash
    pip install pandas
    ```
2.  **Clone the repository or download the files.**
3.  **Run the script** from your terminal:
    ```bash
    python validator.py
    ```

---

### Sample Output
