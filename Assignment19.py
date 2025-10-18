"""Assignment 19
Challenge: Implement the sorting algorithm without using any built-in sorting functions.

====================================
Description: Develop a function called sort_list that takes a list of numbers as input
and returns a new list containing the same elements sorted in ascending order."""



def sort_list(numbers):

        # Make a copy of the list so the original is not changed
        sorted_numbers = numbers.copy()
        list_length = len(sorted_numbers)

        # Sort
        for pass_number in range(list_length):
            for index in range(0, list_length - pass_number - 1):
                if sorted_numbers[index] > sorted_numbers[index + 1]:
                    # Swap the numbers
                    sorted_numbers[index], sorted_numbers[index + 1] = sorted_numbers[index + 1], sorted_numbers[index]

        return sorted_numbers

    # Example usage
my_numbers = [5, 2, 9, 1, 7]
print("Original list:", my_numbers)
print("Sorted list:", sort_list(my_numbers))
