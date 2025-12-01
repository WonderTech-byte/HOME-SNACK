number = [4, 7, 9, 6, 9, 87, 96, 20, 11, 13, 17]
print(number)

def sum_of_third_elements(*numbers):
    sum_of_numbers = 0
    for count in range(3, len(numbers), 3):
        sum_of_numbers += numbers[count] 
    return sum_of_numbers


def sum_of_first_middle_last(*numbers):
    
        
print(sum_of_third_elements(*number))
