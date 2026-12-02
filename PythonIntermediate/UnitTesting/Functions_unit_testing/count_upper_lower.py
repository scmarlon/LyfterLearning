# Exercise 5: Create a function that takes a string and counts the number of uppercase and lowercase letters

def number_upper_and_lower_function(string):
    upper_counter = 0
    lower_counter = 0
    for i in range(len(string)):
        if string[i].isupper(): # This will check if the character is an uppercase letter using the isupper() method. If it is, it will increment the upper_counter variable by 1.
            upper_counter += 1
        elif string[i].islower():
            lower_counter += 1
    return upper_counter, lower_counter