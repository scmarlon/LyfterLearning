import FreeSimpleGUI as sg

from Logic.finance_manager import FinanceManager

finance_manager = FinanceManager()


def display_add_category_window():
    categories = finance_manager.get_categories()
    layout = [
        [sg.Text("Add Category")],
        [sg.Text("Category Name:"), sg.Input(enable_events=True, key="-CATEGORY_NAME-")],
        [sg.Button("Add",key="-ADD-", disabled=True), sg.Button("Cancel")], #Add button is gonna be disabled... the user have to type the new category.
        [sg.Listbox(values=categories, key="-CATEGORIES-", size=(30, 5))],
    ]
    

    window = sg.Window("Add Category", layout)

    while True:
        event, values = window.read()
        if event == "-CATEGORY_NAME-": #If there ir a event in CATEGORY_NAME the add button is gonna be able again.
            window["-ADD-"].update(disabled=not bool(values["-CATEGORY_NAME-"].strip()))
        elif event == sg.WIN_CLOSED or event == "Cancel":
            break  
        elif event == "-ADD-":
            category_name = values["-CATEGORY_NAME-"]
            new_category = finance_manager.add_category(category_name)
            if new_category:
                sg.popup("Category added successfully!")
                break
            sg.popup_error("Category already exists.")

    window.close()