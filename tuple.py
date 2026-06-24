# 1. Create a tuple containing the names of 5 different cities
cities = ("Hyderabad", "Delhi", "Goa", "Mumbai", "Nagpur")
print("Cities tuple:", cities)
print("Type:", type(cities))

# 2. Function to return the first and last elements of a tuple
def get_first_last(t):
    return (t[0], t[-1])

print("First and last city:", get_first_last(cities))

# 3. Create a tuple of tuples with student names and grades
student_details = (
    ("Rachana", 100),
    ("Navya", 75),
    ("Ashwini", 80),
    ("Krishnaveni", 90),
    ("Chikitha", 85),
    ("Priya", 83)
)
print("Student details:", student_details)

# 4. Function to return a new tuple with student names sorted alphabetically
def sort_student_names(details):
    return tuple(sorted([name for name, _ in details]))

print("Sorted student names:", sort_student_names(student_details))

# 5. Function to practice tuple unpacking
def unpack_student_info(info_tuple):
    name, score, grade = info_tuple
    print("Name:", name)
    print("Score:", score)
    print("Grade:", grade)

# Example test for unpacking
student_info = ("Rachana", 100, "A+")
unpack_student_info(student_info)

