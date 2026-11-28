from pathlib import Path
from prettytable import PrettyTable
import create_pattern as cp
import datetime


DATA_DIR = Path("Data")
LOGS_FILE = DATA_DIR / "logs.txt"
EXPENDITURE_FILE = DATA_DIR / "expenditure.txt"
BALANCE_FILE = DATA_DIR / "currentbalance.txt"


def file_check():
    """Create the data folder and required files if they are missing."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for data_file in (LOGS_FILE, EXPENDITURE_FILE, BALANCE_FILE):
        data_file.touch(exist_ok=True)

    if BALANCE_FILE.stat().st_size == 0:
        BALANCE_FILE.write_text("0\n", encoding="utf-8")


def _balance_():
    global balance
    with BALANCE_FILE.open("r", encoding="utf-8") as bfile:
        bal = bfile.readline().strip()
        balance = int(bal)
        return balance


def check_balance(balance):
    with BALANCE_FILE.open("w", encoding="utf-8") as bfile:
        print(balance, file=bfile)


def currentbalance(balance):
    states = PrettyTable(["Name", "Balance"])
    states.add_row(["Ahmad", balance])
    print(states)
    print("\n")


def logs(amount, transaction_type):
    with LOGS_FILE.open("a", encoding="utf-8") as logfile:
        dt = datetime.datetime.today()
        time = dt.strftime("%H:%M")
        date_ = dt.date()
        print(f"{transaction_type} | {amount} | {time} | {date_}", file=logfile)


def Transaction_history():
    tran = PrettyTable(["Transaction type", "Amount", "Time", "Date"])
    with LOGS_FILE.open("r", encoding="utf-8") as thfile:
        lines = thfile.readlines()

    for line in reversed(lines):
        if "|" in line:
            parts = [part.strip() for part in line.split("|")]
            if len(parts) == 4:
                tran.add_row(parts)

    print(tran)
    print("\n")


def expenditure_history():
    table = PrettyTable(["Withdrawed Amount", "Reason", "Time", "Date"])
    with EXPENDITURE_FILE.open("r", encoding="utf-8") as expfile:
        lines = expfile.readlines()

    for line in reversed(lines):
        if "|" in line:
            parts = [part.strip() for part in line.split("|")]
            if len(parts) == 4:
                table.add_row(parts)

    print(table)
    print("\n")


def Expenditure_add(amount, reason):
    with EXPENDITURE_FILE.open("a", encoding="utf-8") as expfile:
        tm = datetime.datetime.today()
        time = tm.strftime("%H:%M")
        date_ = tm.date()
        print(f"{amount} | {reason} | {time} | {date_}", file=expfile)


def withdraw():
    global balance
    amount = int(input("Enter Amount : "))
    reasons = input("Enter reason : ")

    if amount <= balance:
        balance -= amount
        print("\t" * 2 + f"{amount} has been withdrawed from your account\n")
        logs(amount, "Withdraw")
        Expenditure_add(amount, reasons)
    else:
        print("\t" * 2 + "Sir, You dont have enough balance\n")

    check_balance(balance)
    return balance


def deposit():
    global balance
    amount = int(input("Enter amount : "))
    balance += amount
    print("\t" * 2 + f"{amount} has been desposited to your account\n")
    logs(amount, "Desposit")
    check_balance(balance)
    return balance


def end():
    print("\n")
    print("\t" * 3 + "if you want to continue to menu (y/n)")
    cmd = input(">>>>>>")

    if cmd.lower() == "y":
        menu()
    elif cmd.lower() == "n":
        sys.exit()
    else:
        print("\t" * 3 + "Sir, you entered a wrong command. I am taking you to Menu")
        menu()


def menu():
    cp.word("Menu", "#")
    print("Choose the option......!")
    print("\t" * 5 + "1. Withdraw")
    print("\t" * 5 + "2. Deposit")
    print("\t" * 5 + "3. Current balance")
    print("\t" * 5 + "4. Transaction History")
    print("\t" * 5 + "5. Expenditure History")
    print("\t" * 5 + "6. Exit")

    num = int(input("Enter Number :- "))

    if num == 1:
        withdraw()
        end()
    elif num == 2:
        deposit()
        end()
    elif num == 3:
        currentbalance(balance)
        end()
    elif num == 4:
        Transaction_history()
        end()
    elif num == 5:
        expenditure_history()
        end()
    elif num == 6:
        sys.exit()
    else:
        print("\t" * 2 + "Sir, you entered a wrong command.")
        menu()


import sys

file_check()
_balance_()
menu()
