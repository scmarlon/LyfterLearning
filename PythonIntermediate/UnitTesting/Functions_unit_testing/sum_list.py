#Exercise 3: Create a function that takes a list of numbers as an argument and returns the sum of those numbers.

def sum_numbers_function(list):
    total = 0
    for n in list:
        total += n
    return total