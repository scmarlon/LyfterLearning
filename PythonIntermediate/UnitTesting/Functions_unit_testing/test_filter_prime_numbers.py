from filter_prime_numbers import list_numbers_function

#Test case for return a list of prime numbers
def test_list_numbers_function_with_prime_numbers():
    numbers_list = [1, 4, 6, 7, 13, 9, 67]
    result = list_numbers_function(numbers_list)
    assert result == [7, 13, 67]

#Test case for return an empty list when it has no prime numbers
def test_list_numbers_function_with_no_prime_numbers():
    numbers_list = [1, 4, 6, 8, 9, 10]
    result = list_numbers_function(numbers_list)
    assert result == []

#Test case for return when the list has only one prime number
def test_list_numbers_function_with_one_prime_number():
    numbers_list = [1, 4, 6, 8, 9, 10, 11, 12, 14]
    result = list_numbers_function(numbers_list)
    assert result == [11]