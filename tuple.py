# Create a Python script that generates a tuple containing the names of 5 different cities.
# a=("hyderabad","delhi","goa","mumbai","nagpur")
# print(a)
# print(type(a))
# Write a function that takes a tuple as an argument and returns the first and last elements of the tuple
# a=("hyderabad","delhi","goa","mumbai","nagpur")
# first_last=(a[0],a[-1])
# print(first_last)
# Create a tuple of tuples, where each inner tuple contains a student's name and their corresponding grade (e.g., ( ("John", 85), ("Alice", 92) )).
# student_details=(("rachana",100),
#                  ("navya",75),
#                  ("ashwini",80),
#                  ("krishnaveni",90),
#                  ("chikitha",85),
#                  ("priya",83))
# print(student_details)
# Implement a function that takes the tuple of tuples from the previous task and returns a new tuple with the students' names sorted in alphabetical order.
# student_details = (
#     ("rachana", 100),
#     ("navya", 75),
#     ("ashwini", 80),
#     ("krishnaveni", 90),
#     ("chikitha", 85),
#     ("priya", 83)
# )
# result = tuple(sorted([name for name, _ in student_details]))

# print(result)
# Practice tuple unpacking by writing a function that takes a tuple of 3 elements and assigns each element to a separate variable, then prints out the values of these variables.

student_info = ("Rachana", 100, "A+")
name, score, grade = student_info
print("Name:", name)
print("Score:", score)
print("Grade:", grade)
