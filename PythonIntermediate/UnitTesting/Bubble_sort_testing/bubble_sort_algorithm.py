
def bubble_sort(numbers_list : list):
    if not isinstance(numbers_list, list):
            raise TypeError(f"Parameter must be a list!!")
    #Loop through the list as many times as there are elements in the list
    for number_of_iterations in range(0,len(numbers_list) - 1):
        #auxiliary variable to check if any numbers were switched in the current iteration
        counter_auxiliary = False
        for index in range(0, len(numbers_list) - 1 - number_of_iterations):
            current_value = numbers_list[index]
            next_value = numbers_list[index + 1]
            #check if the current index is greater than the next index, if so switch them
            if current_value > next_value:
                numbers_list[index] = next_value
                numbers_list[index + 1] = current_value
                counter_auxiliary = True
        #if no numbers were switched in the current iteration, the list is sorted and we can return it
        if not counter_auxiliary:
            return numbers_list
    return numbers_list