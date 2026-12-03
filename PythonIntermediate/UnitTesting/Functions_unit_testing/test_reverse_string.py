from reverse_string import reverse_string_function

#Test case for return a reversed string
def test_return_reversed_string():
    string_input = "Hello World"
    result = reverse_string_function(string_input)
    assert result == "dlroW olleH"

#Test case when the string is empty, it should return an empty string
def test_return_reversed_string_with_empty_string():
    string_input = ""
    result = reverse_string_function(string_input)
    assert result == ""

#Test case for return a reversed string with special characters
def test_return_reversed_string_with_special_characters():
    string_input = "!.$%&/()"
    result = reverse_string_function(string_input)
    assert result == ")(/&%$.!"