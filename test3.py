students_grade = {
    "alice":85,
    "bob":92,
    "charlie": 78,
}

total_score = 0
for score in students_grade.values():
    total_score += score
class_average = total_score / len(students_grade)
print(f"Class Average:{class_average:.2f}")

top = max(students_grade, key=students_grade.get)
bot = min(students_grade, key=students_grade.get)

print(f"TOP: {top} ({students_grade[top]})")
print(f"BOT: {bot} ({students_grade[bot]})")
print("-" * 30)

search = input("enter name:")
recived = students_grade.get(search,"student not found")

print(f"Result: {recived}")