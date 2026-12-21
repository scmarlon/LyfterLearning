import FreeSimpleGUI as sg

from Logic.finance_manager import FinanceManager
from Gui.category_window import display_add_category_window
from Gui.expense_window import display_add_expense_window
from Gui.income_window import display_add_income_window


finance_manager = FinanceManager()

def display_main_window():
    headings = ["Type", "Title", "Category", "Amount"]
    transactions_data = finance_manager.get_transactions() 
    incomes = finance_manager.get_income()
    expenses = finance_manager.get_expenses()
    layout = [
    [sg.Text("Personal Finance Manager", font=("Arial", 20))],
    [sg.Text(f"Incomes: ${incomes:.2f}", key="-INCOME-", font=("Arial", 13)), sg.Text(f"Expenses: ${expenses:.2f}", key="-EXPENSES-", font=("Arial", 13))],
    [sg.Table(values=transactions_data, headings=headings, auto_size_columns=False, justification='center', num_rows=10, size=(50, 10), key="-TABLE-", enable_events=True, expand_x=True, expand_y=True)],
    [sg.Text("No transactions yet!",font=("Arial", 20), text_color=("Red"), key="-NO-DATA-",visible=not bool(transactions_data), )], #This is visible when there is no transactions yet
    [sg.Button("Add Category"), sg.Button("Add Expense"),sg.Button("Add Income"), sg.Button("Exit")]
    ]


    window = sg.Window("Personal Finance Manager", layout, size=(600, 400), resizable=True)


    while True:
        event, values = window.read()
        
        if event == sg.WIN_CLOSED:
            break
        elif event == "Add Expense":
            display_add_expense_window()
            transactions_data = finance_manager.get_transactions() 
            
            window["-TABLE-"].update(values=finance_manager.get_transactions())
            window["-NO-DATA-"].update(visible=not bool(transactions_data)) #Once the app register a new transaction the message disappears
            expenses = finance_manager.get_expenses()
            window["-EXPENSES-"].update(f"Expenses: ${expenses:.2f}")#Once the app register a new transaction, the EXPENSES text, update the data

        elif event == "Add Income":
            display_add_income_window()
            transactions_data = finance_manager.get_transactions() 

            window["-TABLE-"].update(values=finance_manager.get_transactions())
            window["-NO-DATA-"].update(visible=not bool(transactions_data))#Once the app register a new transaction the message disappears
            incomes = finance_manager.get_income()
            window["-INCOME-"].update(f"Incomes: ${incomes:.2f}")#Once the app register a new transaction, the INCOME text, update the data

        elif event == "Add Category":
            display_add_category_window()
        elif event == "Exit":
            break    
    window.close()    