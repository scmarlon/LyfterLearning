import Data.categories_data as categories_data
from Logic.finance_manager import FinanceManager

#For testing throw the app, its better to try with copies of the original files. 

#Test case for add new category.
def test_add_new_category(tmp_path, monkeypatch): #tmp_paths and monkeypatch, those are helpers for testing with cvs copies from the originals one
    monkeypatch.setattr(categories_data,"categories_csv_path",tmp_path / "categories_data.csv")
    
    categories_data.categories_csv_path.touch()
    manager = FinanceManager()
    result = manager.add_category("Pc games")
    assert result is True
    assert manager.get_categories() == ["Pc Games"]

#Test case for add a category whe is duplicate
def test_add_duplicate_category(tmp_path, monkeypatch):
    monkeypatch.setattr(categories_data,"categories_csv_path",tmp_path / "categories_data.csv")

    categories_data.categories_csv_path.write_text("Food\n")
    manager = FinanceManager()
    result = manager.add_category("Food")
    assert result is False