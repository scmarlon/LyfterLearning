from count_upper_lower import number_upper_and_lower_function

#Test case for good input string with uppercase and lowercase letters
def test_number_upper_and_lower_count():
    string_input = "Hello World"
    result = number_upper_and_lower_function(string_input)
    assert result == (2, 8) 

#Test case for counting uppercase letters only
def test_number_upper_and_lower_count_only_uppercase_letters():
    string_input = "MARLON"
    result = number_upper_and_lower_function(string_input)
    assert result == (6, 0)  # 6 uppercase letters and 0 lowercase letters in the string "MARLON"

#Test case for counting only letter and no special characters
def test_number_upper_and_lower_count_with_special_characters():
    string_input = "H$llo@123"
    result = number_upper_and_lower_function(string_input)
    assert result == (1, 3)  # 1 uppercase letter and 3 lowercase letters in the string "H$llo@123"