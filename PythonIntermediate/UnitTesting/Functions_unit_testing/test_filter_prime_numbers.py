from filter_prime_numbers import list_numbers_function
import pytest

#Test case for return a list of prime numbers
def test_list_numbers_function_with_prime_numbers():
    numbers_list = [1, 4, 6, 7, 13, 9, 67]
    result = list_numbers_function(numbers_list)
    assert result == [7, 13, 67]

#Test case for correct TypeError when the input is not a list
def test_list_numbers_function_without_list_input():
    list_input = "Hello World"
    with pytest.raises(TypeError):
        list_numbers_function(list_input)

#Test case for correct TypeError when the input is a list but contains non-number elements
def test_list_numbers_function_with_list_with_non_number_elements():
    list_input = ["1, 4, 6, 7, 13, 9, 67"]
    with pytest.raises(TypeError):
        list_numbers_function(list_input)