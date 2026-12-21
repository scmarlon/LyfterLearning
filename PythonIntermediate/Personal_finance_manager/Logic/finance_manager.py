from Data.general_data import Transaction_scv_manager
from Data.categories_data import Categories_csv_manager

class FinanceManager:

    def __init__(self):
        self.csv_manager = Transaction_scv_manager()
        self.category_csv_manager = Categories_csv_manager()

    def get_transactions(self):
        transactions_data = self.csv_manager.import_general_data_CSV()
        return transactions_data

    def get_income(self):
        data = self.csv_manager.import_general_data_CSV()
        try:
            total_income = 0
            for row in data:
                for item in row:
                    if isinstance(item, str) and item.startswith("$"):
                        amount = float(item[1:])  # Convert string to float after removing the '$' sign
                        if row[0] == "Income":
                            total_income += amount
            return total_income
        except Exception as e:
            print(f"An error occurred: {e}")
            return

    def get_expenses(self):
        data = self.csv_manager.import_general_data_CSV()
        try:
            total_expenses = 0
            for row in data:
                for item in row:
                    if isinstance(item, str) and item.startswith("$"):
                        amount = float(item[1:]) # Convert string to float after removing the '$' sign
                        if row[0] == "Expense":
                            total_expenses += amount
            return total_expenses
        except Exception as e:
                    print(f"An error occurred: {e}")
                    return

    def get_categories(self):
        return self.category_csv_manager.get_categories_data_CSV()
        
    def add_category(self, category_name):
        return self.category_csv_manager.update_categories_CSV(category_name)

    def add_expense(self, title, category, amount):
        return self.csv_manager.update_general_data_CSV(["Expense", title, category, f"${amount}"])

    def add_income(self, title, category, amount):
        return self.csv_manager.update_general_data_CSV(["Income", title, category, f"${amount}"])