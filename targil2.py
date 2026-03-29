"""Write a function that receives an unsorted list of numbers and return the median"""
def find_median(numbers: list) -> float:
    numbers.sort()
    if len(numbers) % 2 == 0:
        middle = numbers[len(numbers) // 2]
        second_middle = (numbers[(len(numbers)// 2) - 1])
        median_even = (middle + second_middle) / 2
        return median_even
    else:
        middle_odd = numbers[len(numbers) // 2]
        return float(middle_odd)


print(find_median([3, 1, 4, 1, 5]))




numbers_list_even = [2, 7, 9, 10]
numbers_list_odd = [3, 1, 4, 1, 5]
