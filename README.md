# Python Practice Tasks – Assignment 5

This assignment focuses on working with dictionaries, lists, and basic data manipulation. The tasks help you practice looking up values in a dictionary, normalizing user input, and extracting and reversing elements from a list.

---

## Task 1 – Student Marks Lookup Using a Dictionary

### Description  
This program stores student names and their marks in a dictionary. It then asks the user to enter a student's name and looks up their marks in the dictionary. Before performing the lookup, the program cleans and formats the input so that common variations in capitalization and spacing do not cause lookup errors.

### Concepts Practiced

- Using a Python dictionary to store key–value pairs (student name → marks)  
- Taking user input and using it as a dictionary key  
- Cleaning and normalizing user input using string methods (for example, trimming spaces and standardizing capitalization)  
- Checking whether a key exists in a dictionary using membership (`in`)  
- Accessing and printing values from a dictionary in a user-friendly format  
- Providing clear feedback when a record is not found  

### Expected Behavior

- The program prompts the user to enter the name of a student.  
- The input is cleaned (extra spaces removed and capitalization standardized).  
- If the name exists in the dictionary, the program prints the corresponding marks.  
- If the name does not exist, the program prints a message indicating that the student was not found.

---

## Task 2 – Extracting and Reversing Elements from a List

### Description  
This program starts with a predefined list of numbers and first prints the original list. It then extracts the first five elements from the list and stores them in a new list. Finally, it creates a reversed version of this extracted list and displays both the extracted list and its reversed form.

### Concepts Practiced

- Working with Python lists and indexing  
- Iterating over part of a list using a `for` loop and index values  
- Building a new list by appending selected elements from an existing list  
- Reversing a list and converting the result into a list structure  
- Printing intermediate and final results to understand how data is transformed  

### Expected Behavior

- The program displays the original list of numbers.  
- It then shows a new list containing only the first five elements of the original list.  
- Finally, it prints a reversed version of that extracted list.  
- The output clearly labels each step so the user can see the transformation from original list → extracted list → reversed extracted list.
