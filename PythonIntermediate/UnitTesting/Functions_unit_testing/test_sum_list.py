from sum_list import sum_numbers_function

#Test cases for returning the sum of a list of numbers
def test_return_sum_of_list():
    list_input = [1, 2, 3, 4, 5]
    result = sum_numbers_function(list_input)
    assert result == 15

#Test case for empty list return 
def test_return_sum_of_empty_list():
    list_input = []
    result = sum_numbers_function(list_input)
    assert result == 0

#Test case for returning the sum of negative numbers
def test_return_sum_of_negative_numbers():
    list_input = [-1, -2, -3, -4, -5]
    result = sum_numbers_function(list_input)
    assert result == -15