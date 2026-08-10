print("Welcome to the Data Analyzer and Tranformer program")
dataset = []
dataset_2d = []
def input_1d():
    """Takes input from the user and stores the elements in a 1D array."""
    global dataset
    n = int(input("Enter number of elements: "))
    dataset = []
    for i in range(n):
        value = int(input(f"Enter element {i+1}: "))
        dataset.append(value)
    print("\n1D Array Stored Successfully.")
    print(dataset)
def input_2d():
    """Takes input from the user and stores the elements in a 2D array."""
    global dataset_2d
    rows = int(input("Enter number of rows: "))
    cols = int(input("Enter number of columns: "))
    dataset_2d = []
    for i in range(rows):
        row = []
        print(f"\nEnter values for Row {i+1}")
        for j in range(cols):
            value = int(input(f"Element [{i}][{j}] : "))
            row.append(value)
        dataset_2d.append(row)
    print("\n2D Array Stored Successfully.")
def display_2d():
    """Displays the stored 2D array in a formatted form."""
    if len(dataset_2d) == 0:
        print("No 2D Array Available.")
        return
    print("\n2D Array\n")
    for row in dataset_2d:
        for value in row:
            print(f"{value:5}", end="")
        print()
def show_docs():
    """Displays the documentation of selected functions."""
    print("\nFunction Documentation\n")
    print(input_1d.__doc__)
    print(input_2d.__doc__)
    print(display_2d.__doc__)
def display_summary():
    """Displays a summary of the 1D dataset."""
    if len(dataset) == 0:
        print("\nNo 1D Array Available.")
        return

    print("\n===== DATA SUMMARY =====")
    print("Total Elements :", len(dataset))
    print("Minimum Value  :", min(dataset))
    print("Maximum Value  :", max(dataset))
    print("Sum            :", sum(dataset))
    print("Average        :", round(sum(dataset)/len(dataset), 2))

def calculate_average():
    """Calculates and displays the average of the dataset."""
    if len(dataset) == 0:
        print("\nNo Data Available.")
        return

    total = 0
    for i in dataset:
        total += i
    average = total / len(dataset)
    print("\nAverage =", round(average, 2))

def find_duplicates():
    """Finds and displays duplicate values in the dataset."""
    if len(dataset) == 0:
        print("\nNo Data Available.")
        return
    duplicates = []
    for i in dataset:
        if dataset.count(i) > 1 and i not in duplicates:
            duplicates.append(i)
    if duplicates:
        print("\nDuplicate Values :", duplicates)
    else:
        print("\nNo Duplicate Values Found.")

def display_unique():
    """Finds and displays unique values in the dataset."""
    if len(dataset) == 0:
        print("\nNo Data Available.")
        return
    unique = []
    for i in dataset:
        if i not in unique:
            unique.append(i)
    print("\nUnique Values :", unique)

def dataset_statistics():
    """Calculates and returns basic statistics of the dataset."""
    if len(dataset) == 0:
        return None
    minimum = min(dataset)
    maximum = max(dataset)
    total = sum(dataset)
    average = total / len(dataset)
    return minimum, maximum, total, average

def display_statistics():
    """Displays the statistics of the dataset."""
    result = dataset_statistics()
    if result is None:
        print("\nNo Data Available.")
        return
    minimum, maximum, total, average = result
    print("\n===== DATASET STATISTICS =====")
    print("Minimum :", minimum)
    print("Maximum :", maximum)
    print("Sum     :", total)
    print("Average :", round(average, 2))       

def add_numbers(*args):
    """Adds numbers passed using variable-length positional arguments."""
    if len(args) == 0:
        print("\nNo numbers provided.")
        return
    total = sum(args)
    print("\nNumbers :", args)
    print("Total   :", total)

def args_input():
    """Takes numbers from the user and passes them using *args."""
    n = int(input("\nHow many numbers do you want to add? "))
    numbers = []
    for i in range(n):
        value = int(input(f"Enter Number {i+1}: "))
        numbers.append(value)
    add_numbers(*numbers)

def dataset_summary(**kwargs):
    """Displays dataset information passed using variable-length keyword arguments."""
    print("\n===== DATASET SUMMARY =====")
    for key, value in kwargs.items():
        print(f"{key} : {value}")

def kwargs_demo():
    """Creates and displays a dataset summary using **kwargs."""
    if len(dataset) == 0:
        print("\nNo Dataset Available.")
        return
    dataset_summary(
        Total_Elements=len(dataset),
        Minimum=min(dataset),
        Maximum=max(dataset),
        Sum=sum(dataset),
        Average=round(sum(dataset)/len(dataset), 2)
    )
def show_all_docs():
    """Displays the documentation of all major functions."""
    print("\n========== FUNCTION DOCUMENTATION ==========\n")
    print("input_1d()")
    print(input_1d.__doc__)
    print("\ninput_2d()")
    print(input_2d.__doc__)
    print("\ndisplay_2d()")
    print(display_2d.__doc__)
    print("\ndisplay_summary()")
    print(display_summary.__doc__)
    print("\ncalculate_average()")
    print(calculate_average.__doc__)
    print("\nfind_duplicates()")
    print(find_duplicates.__doc__)
    print("\ndisplay_unique()")
    print(display_unique.__doc__)
    print("\ndataset_statistics()")
    print(dataset_statistics.__doc__)
    print("\nadd_numbers()")
    print(add_numbers.__doc__)
    print("\ndataset_summary()")
    print(dataset_summary.__doc__)

def factorial(n):
    """Calculates the factorial of a number using recursion."""
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)
def factorial_demo():
    """Takes a number from the user and displays its factorial."""
    num = int(input("\nEnter a number: "))
    if num < 0:
        print("Factorial is not possible for negative numbers.")
        return
    print(f"Factorial of {num} = {factorial(num)}")
def fibonacci(n):
    """Returns the nth Fibonacci number using recursion."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)
def fibonacci_demo():
    """Takes the number of terms and displays the Fibonacci series."""
    n = int(input("\nEnter number of terms: "))
    if n <= 0:
        print("Enter a positive number.")
        return
    print("\nFibonacci Series:")
    for i in range(n):
        print(fibonacci(i), end=" ")
    print()
def lambda_filter():
    """Separates even and odd dataset values using lambda and filter."""
    if len(dataset) == 0:
        print("\nNo Dataset Available.")
        return
    even = list(filter(lambda x: x % 2 == 0, dataset))
    odd = list(filter(lambda x: x % 2 != 0, dataset))
    print("\nOriginal Data :", dataset)
    print("Even Numbers  :", even)
    print("Odd Numbers   :", odd)
def sort_dataset():
    """Sorts the dataset in ascending and descending order."""
    if len(dataset) == 0:
        print("\nNo Dataset Available.")
        return
    ascending = sorted(dataset)
    descending = sorted(dataset, reverse=True)
    temp = dataset.copy()
    temp.sort()
    print("\nOriginal Data :", dataset)
    print("Ascending     :", ascending)
    print("Descending    :", descending)
    print("Using sort()  :", temp)

def menu():
    """Displays the main menu and controls the project operations."""
    while True:
        print("\n" + "=" * 55)
        print("      DATA ANALYZER & TRANSFORMER")
        print("=" * 55)
        print("1. Input 1D Array")
        print("2. Input 2D Array")
        print("3. Display 2D Array")
        print("4. Display Summary")
        print("5. Calculate Average")
        print("6. Find Duplicate Values")
        print("7. Display Unique Values")
        print("8. Dataset Statistics")
        print("9. Add Numbers (*args)")
        print("10. Dataset Summary (**kwargs)")
        print("11. Display Function Documentation")
        print("12. Factorial (Recursion)")
        print("13. Fibonacci (Recursion)")
        print("14. Filter Even/Odd (Lambda)")
        print("15. Sort Dataset")
        print("16. Exit")
        try:
            choice = int(input("\nEnter Your Choice : "))
            if choice == 1:
                input_1d()
            elif choice == 2:
                input_2d()
            elif choice == 3:
                display_2d()
            elif choice == 4:
                display_summary()
            elif choice == 5:
                calculate_average()
            elif choice == 6:
                find_duplicates()
            elif choice == 7:
                display_unique()
            elif choice == 8:
                display_statistics()
            elif choice == 9:
                args_input()
            elif choice == 10:
                kwargs_demo()
            elif choice == 11:
                show_all_docs()
            elif choice == 12:
                factorial_demo()
            elif choice == 13:
                fibonacci_demo()
            elif choice == 14:
                lambda_filter()
            elif choice == 15:
                sort_dataset()
            elif choice == 16:
                print("\n===================================")
                print(" Thank You for Using This Project ")
                print("===================================")
                break
            else:
                print("\nInvalid Choice. Please Try Again.")
        except ValueError:
            print("\nPlease Enter Numbers Only.")
        except Exception as e:
            print("\nError :", e)
if __name__ == "__main__":
    menu()
