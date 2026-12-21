import csv
import os

#Basically this is a "helper" to get the path easier, the files can be any place 
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
finance_csv_path = os.path.join(BASE_DIR, 'finance_data.csv') #Get finance_csv_path


class Transaction_scv_manager:

    #Get all transactions data form finance_csv_path
    def import_general_data_CSV(self):
        data = []
        try:
            with open(finance_csv_path, mode='r') as file: 
                reader = csv.DictReader(file)
                for row in reader:
                    type_ = row['Type']
                    title = row['Title']
                    category = row['Category']
                    amount = row['Amount']
                    data.append([type_, title, category, amount])
            return data

        except FileNotFoundError:
            print("File not found.")
            return []

    #Export new data to finance_csv_path
    def export_general_data_CSV(self, new_data):
        try:
            with open(finance_csv_path, mode='w', newline='', encoding='utf-8' ) as file:
                writer = csv.writer(file)
                writer.writerow(['Type', 'Title', 'Category', 'Amount'])
                writer.writerow(new_data)
            return True
        except Exception as e:
            print(f"An error occurred while exporting data to CSV: {e}")
            return False

    #Update data finance_csv_path
    def update_general_data_CSV(self, new_data):
        general_data = self.import_general_data_CSV()
        if general_data == []:
            return self.export_general_data_CSV(new_data)
        else:
            try:
                with open(finance_csv_path, mode='a', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file)
                    writer.writerow(new_data)
                return True
            except Exception as e:
                print(f"An error occurred while updating general data in CSV: {e}")
                return False