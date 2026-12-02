from sort_words import sort_string_function

#Test case for return a sorted string
def test_sort_string_function_with_unsorted_string():
    input_string = "python-variable-function-computer-monitor"
    result = sort_string_function(input_string)
    assert result == "computer-function-monitor-python-variable"

#Test case for return a sorted string when the string is already sorted
def test_sort_string_function_already_sorted():
    input_string = "abundance-environment-knowledge-learning"
    result = sort_string_function(input_string)
    assert result == "abundance-environment-knowledge-learning" 

#Test case with empty string, it should return an empty string
def test_sort_string_function_with_empty_string():
    input_string = ""
    result = sort_string_function(input_string)
    assert result == ""