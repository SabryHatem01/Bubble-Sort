# برنامج ترتيب درجات الطلاب باستخدام Bubble Sort

# إدخال درجات الطلاب
grades = [70, 85, 60, 90, 75]

print("درجات الطلاب قبل الترتيب:")
print(grades)

n = len(grades)

for i in range(n):
    for j in range(0, n - i - 1):
        if grades[j] > grades[j + 1]:
            grades[j], grades[j + 1] = grades[j + 1], grades[j]

grades.reverse()

print("\nدرجات الطلاب بعد الترتيب من الأعلى إلى الأقل:")
print(grades)

# تحديد الطالب الأول
top_student_grade = grades[0]
print("\nأعلى درجة في المادة:", top_student_grade)
