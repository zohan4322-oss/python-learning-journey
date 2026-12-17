marks = [78, 85, 92, 67, 88]

def calculate_average(marks):
    try:
        return sum(marks) / len(marks)
    except ZeroDivisionError:
        raise ValueError("Marks list is empty.") 

try:
    index = int(input("Enter the index you want to access: "))
    print("Selected mark is:", marks[index])  
except ValueError:
    print("Invalid number.")
except IndexError:
    print("Invalid index.")
else:
    try:
        print("Average of all marks is:", calculate_average(marks))
    except ValueError as e:
        print(e)
finally:
    print("Program finished!")


