from bubble_sort_algorithm import bubble_sort
import random
import pytest

#Test case for sorting a short list of numbers
def test_bubble_sort_algorithm_with_short_list():
    list_input = [2, 1, 3, 5]
    result = bubble_sort(list_input)
    list_input.sort()
    assert result == list_input

#Test case for sorting a long list of numbers with more than 100 elements
def test_bubble_sort_algorithm_with_long_list_more_than_100_elements():
    list_input = []
    for number in range(0, 110):
        number = random.randint(0, 1000)
        list_input.append(number)
    result = bubble_sort(list_input)
    list_input.sort()
    assert result == list_input

#Test case for sorting an empty list
def test_bubble_sort_algorithm_with_empty_list():
    list_input = []
    result = bubble_sort(list_input)
    assert result == list_input

#Test case for correct TypeError when the input is not a list
def test_bubble_algorithm_with_non_comparable_elements():
    list_input = {3,5,4,1,2}
    with pytest.raises(TypeError):
        bubble_sort(list_input)