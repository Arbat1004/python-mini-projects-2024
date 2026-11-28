# Savings Bank

A console-based savings bank mini project with deposits, withdrawals, balance tracking, transaction history, and expenditure history.

The program creates the `Data` folder and missing `logs.txt`, `expenditure.txt`, and `currentbalance.txt` files automatically.

## Requirements

- Python 3.9 or newer
- `prettytable`

Install dependencies:

```bash
pip install -r requirements.txt
```

The project also expects a local `create_pattern.py` module for printing the menu banner.

## Run

```bash
cd Savings-Bank
python savings_bank.py
```

## Menu

1. Withdraw money
2. Deposit money
3. View the current balance
4. View transaction history
5. View expenditure history
6. Exit

## Data files

- `currentbalance.txt`: current balance, initially `0`
- `logs.txt`: deposits and withdrawals
- `expenditure.txt`: withdrawals and reasons

The original project behavior is preserved. Google Drive upload and fetch features are not included.
