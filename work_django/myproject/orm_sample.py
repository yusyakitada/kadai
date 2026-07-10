import os
import django
from django.db.models import Q
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()
from educationapp.models import Student, SchoolClass, Course, Profile
school_class = SchoolClass.objects.create(name="テストのクラス", description="サンプルデータ実行用のクラス")
course1 = Course.objects.create(title="数学", description="基礎数学", 
                                start_date="2024-04-01", end_date="2024-07-01")
course2 = Course.objects.create(title="英語", description="英語基礎", 
                                start_date="2024-04-01", end_date="2024-07-01")

student1 = Student.objects.create(name="カツオ", age=22, 
                                enrollment_date="2024-04-10", class_assigned=school_class)
student1.courses.add(course1, course2)
students = Student.objects.all()
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【全ての生徒】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
for student in students:
    print(f"🆔 ID: {student.id} | 👤 名前: {student.name} | 🎂 年齢: {student.age} | 🏫 クラス: {student.class_assigned.name}")
students_age_21 = Student.objects.filter(age=21)
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【年齢が21の生徒】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
if students_age_21.exists():
    for student in students_age_21:
        print(f"🆔 ID: {student.id} | 👤 名前: {student.name}")
else:
    print("⚠️ 該当する生徒はいません。")
students_katsuo_22 = Student.objects.filter(age=22, name="カツオ")
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【カツオ（22歳）】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
if students_katsuo_22.exists():
    for student in students_katsuo_22:
        print(f"🆔 ID: {student.id} | 👤 名前: {student.name}")
else:
    print("⚠️ 該当する生徒はいません。")
students_and = Student.objects.filter(Q(age=22) & Q(name="カツオ"))
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【Qオブジェクト（AND条件: 年齢22歳 かつ 名前カツオ）】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
if students_and.exists():
    for student in students_and:
        print(f"🆔 ID: {student.id} | 👤 名前: {student.name} | 🎂 年齢: {student.age}")
else:
    print("⚠️ 条件に合う生徒はいません。")
students_or = Student.objects.filter(Q(age=19) | Q(name__icontains="田"))
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【Qオブジェクト（OR条件: 年齢19歳 または 名前に'田'を含む）】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
if students_or.exists():
    for student in students_or:
        print(f"🆔 ID: {student.id} | 👤 名前: {student.name} | 🎂 年齢: {student.age}")
else:
    print("⚠️ 条件に合う生徒はいません。")
students_not = Student.objects.filter(~Q(age=22))
print("\n＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
print("📌 【Qオブジェクト（NOT条件: 年齢が22ではない）】")
print("＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝＝")
if students_not.exists():
    for student in students_not:
        print(f"🆔 ID: {student.id} | 👤 名前: {student.name} | 🎂 年齢: {student.age}")
else:
    print("⚠️ 条件に合う生徒はいません。")
try:
    student = Student.objects.get(id=1)
    student.age = 99
    student.save()
    print(f"\n✅ ID=1 の生徒（{student.name}）の年齢を {student.age} に更新しました。")
except Student.DoesNotExist:
    print("\n⚠️ ID=1 の生徒が見つかりません。")
student2 = Student(name="鈴木", age=25, enrollment_date="2024-04-15", class_assigned=school_class)
student2.save()
print(f"\n✅ 新しい生徒 {student2.name}（{student2.age}歳）を追加しました。")
profile = Profile.objects.create(student=student1, address="東京都", phone_number="090-9999-9999", bio="トンチが得意です。")
print(f"\n✅ プロフィールを作成: {student1.name}（住所: {profile.address}, 電話番号: {profile.phone_number}, 自己紹介: {profile.bio}）")
try:
    student = Student.objects.get(id=1)
    student.delete()
    print("\n✅ ID=1 の生徒を削除しました。")
except Student.DoesNotExist:
    print("\n⚠️ ID=1 の生徒が見つかりません。")
