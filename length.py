
def lengthOf(*number):
    count = 0
    for _ in number:
        count +=1
    return count

def sum_of(*numbers):
    sum_of_numbers = 0
    for arg in numbers:
        sum_of_numbers += arg  
    return sum_of_numbers

def sum_of_odd_positions(*numbers):
    sum_of_numbers = 0
    for count in range(0, len(numbers), 3):
        print(count)
        sum_of_numbers += numbers[count] 
    return sum_of_numbers

def odd_multiplication(*numbers):
    product = 1
    for count in range(2, len(numbers), 2):
        product *= numbers[count] 
    return product

def averageOf(*numbers):
    average = 0
    sum_of_digit = 0
    for digits in numbers:
        sum_of_digit += digits
        average = sum_of_digit /len(numbers)
    return average

def largestOf(*numbers):
    largest = numbers[0]
    for digit in numbers:
        if largest < digit:
            largest = digit
    return largest

def smallestOf(*numbers):
    smallest = numbers[0]
    for digit in numbers:
        if smallest > digit:
            smallest = digit
    return smallest

def check_last_first_index(*words):
    strings = []
    for string in words:
        string = string.strip().replace(" ", "")
        if len(string) >= 2 and string[0] == string[-1]:
            strings.append(string)
    return strings
                

    



print(check_last_first_index("samuel", "ayobam     a    ", "amela", " smas"))


