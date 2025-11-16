# كلاس بسيط 
class students:

    # تعريف داله بناء (تستدعى عند انشاء الكائن)
    def __init__(self, name, grad):
        self.name = name
        self.grad = grad

    # داله ترجع اذا كان راسب او ناجح
    def is_passed(self):
        if self.grad >= 50:
            return "Successful"
        else:
            return "Failed"


# إنشاء أربعة كائنات من الكلاس
students_list = [
    students("Ahmed", 70),
    students("Ali", 90),
    students("Sara", 30),
    students("Mohamed", 25)
]

# عدد الطلاب الناجحين والراسبين
passed_count = 0
failed_count = 0

# نستخدم for لطباعة أسماء الطلاب ونتائجهم
for s in students_list:
    result = s.is_passed()
    print(f"{s.name}, :, {result}")

    if result == "Successful":
        passed_count += 1
    else:
        failed_count += 1

print("\n------------------------")
print("عدد الطلاب الناجحين:", passed_count)
print("عدد الطلاب الراسبين:", failed_count)