import Data.general_data as general_data
from Logic.finance_manager import FinanceManager

#For testing throw the app, its better to try with copies of the original files. 

#Test case for get transactions when the csv file does not exist.
def test_get_transactions_when_csv_does_not_exist(tmp_path, monkeypatch): #tmp_paths and monkeypatch, those are helpers for testing with cvs copies from the originals one
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    assert manager.get_transactions() == []

#Test case for get incomes when there is not data in the csv
def test_get_income_when_csv_is_empty(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    assert manager.get_income() == 0

#Test case for get expenses when there is not data in the csv
def test_get_expenses_when_csv_is_empty(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    assert manager.get_expenses() == 0

#Test case for add a new expense
def test_add_expense(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    result = manager.add_expense("Groceries", "Food", 50)

    assert result == True
    assert manager.get_transactions() == [["Expense", "Groceries", "Food", "$50"]]

#Test case for add a new income
def test_add_income(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    result = manager.add_income("Salary", "Work", 1000)

    assert result == True
    assert manager.get_transactions() == [["Income", "Salary", "Work", "$1000"]]

#Test case for get the total calculation for incomes
def test_calculate_income(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    manager.add_income("Salary", "Work", 1000)
    manager.add_income("Bonus", "Work", 200)

    assert manager.get_income() == 1200

#Test case for get the total calculation for expenses
def test_calculate_expenses(tmp_path, monkeypatch):
    monkeypatch.setattr(general_data,"finance_csv_path",tmp_path / "finance_data.csv")

    manager = FinanceManager()

    manager.add_expense("Food", "Groceries", 50)
    manager.add_expense("Rent", "Housing", 500)

    assert manager.get_expenses() == 550