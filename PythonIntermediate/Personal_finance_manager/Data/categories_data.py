import csv
import os

#Basically this is a "helper" to get the path easier, the files can be any place 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
finance_csv_path = os.path.join(BASE_DIR, 'finance_data.csv') #Get finance_csv_path
categories_csv_path = os.path.join(BASE_DIR, 'categories_data.csv')#Get categories_csv_path


class Categories_csv_manager:
    #Get all categories from finance_data... 
    def get_categories_from_general_data(self):
        categories = []
        try:
            with open(finance_csv_path, mode='r') as file: 
                reader = csv.DictReader(file)
                for row in reader:
                    category = row['Category']
                    if category not in categories:
                        categories.append(category)
                    
            return categories

        except FileNotFoundError:
            print("No existing finance data CSV file found.")
            return []

    #Export the categories that it get from finance_data.csv to categories_data.csv
    def export_data_to_categories_csv(self):
            categories = self.get_categories_from_general_data()
            if not categories:
                print("No categories to export.")
                return []
            try:
                with open(categories_csv_path, mode='w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    for category in categories:
                        writer.writerow([category])
                    return categories
            except OSError as error:
                print(f"Error exporting categories: {error}")
                return []

    #This is where the app get all the categories to show in the different Listbox
    def get_categories_data_CSV(self):
        if not os.path.exists(categories_csv_path):
            return self.export_data_to_categories_csv()
        
        categories = []

        with open(categories_csv_path, mode='r', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if row:
                    categories.append(row[0])
        return categories


    def update_categories_CSV(self, new_category):
        try:
            categories = self.get_categories_data_CSV()
            #This if checks the sensitive case for lower and upper case
            if new_category.strip().casefold() in [c.casefold() for c in categories]:
                return False

            new_category = new_category.strip().title()

            with open(categories_csv_path, mode='a', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow([new_category])
            return True
        except Exception as e:
            print(f"An error occurred while updating categories in CSV: {e}")
            return False