import FreeSimpleGUI as sg

from Logic.finance_manager import FinanceManager
finance_manager = FinanceManager()

#This function is called when the user type in the input -AMOUNT-... to not accept numbers .
def validation_integers(data_input):
    return data_input.isdigit() or data_input == ""

def display_add_expense_window():
    categories = finance_manager.get_categories()
    layout = [
        [sg.Text("Add Expense")],
        [sg.Text("Title:"), sg.Input(key="-TITLE-", enable_events=True)],
        [sg.Text("Category:"), sg.Combo(values=categories, key="-CATEGORY-", enable_events=True, readonly=True)],
        [sg.Text("Amount:"), sg.Input(key="-AMOUNT-", enable_events=True, )],
        [sg.Button("Add",key="-ADD-", disabled=True), sg.Button("Cancel")], #Add button is gonna be disabled... the user have to fill up the information.
    ]

    window = sg.Window("Add Expense", layout, finalize= True)

    #This validation if to prevent the user from typing a number. Use tkinter for it.
    validation_for_tkinter = window.TKroot.register(validation_integers)
    window['-AMOUNT-'].Widget.config(validate="key", validatecommand=(validation_for_tkinter, '%P'))
    

    while True:
        event, values = window.read()
        if event in ["-TITLE-", "-CATEGORY-", "-AMOUNT-"]: #If there ir a event and the 3 fields are filled, the add button is gonna be able again.
            all_fields_filled = (
                bool(values["-TITLE-"].strip()) and
                bool(values["-CATEGORY-"]) and
                bool(values["-AMOUNT-"].strip())
            )
            window["-ADD-"].update(disabled=not all_fields_filled)

        if event == ["-AMOUNT-"] and values["-AMOUNT-"]:
            if values['-AMOUNT-'][-1] not in '0123456789':
                window['-AMOUNT-'].update(values['-AMOUNT-'][:-1])

        if event == sg.WIN_CLOSED or event == "Cancel":
            break
        elif event == "-ADD-":
            title = values["-TITLE-"]
            category = values["-CATEGORY-"]
            amount = values["-AMOUNT-"]
            new_expense = finance_manager.add_expense(title, category, amount)
            if new_expense:
                sg.popup("Expense added successfully!")
                break
            else:
                sg.popup_error("Something went wrong!")
    window.close()