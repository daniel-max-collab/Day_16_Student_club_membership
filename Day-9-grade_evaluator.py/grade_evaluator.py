name = input("Enter student name: ")
score = float(input("Enter score (0-100): "))

if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else:
    grade = 'F'

print(f"Student: {name}")
print(f"Score: {score}")
print(f"Grade: {grade}")
```

Day 10 - age_category.py:

```python
name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age <= 12:
    category = "Child"
elif age <= 19:
    category = "Teen"
elif age <= 59:
    category = "Adult"
else:
    category = "Senior"

print(f"Name: {name}")
print(f"Age: {age}")
print(f"Category: {category}")
