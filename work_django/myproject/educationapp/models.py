from django.db import models
class SchoolClass(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
class Course(models.Model):
    title = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    enrollment_date = models.DateField()
    class_assigned = models.ForeignKey(
        SchoolClass, 
        on_delete=models.CASCADE, 
        related_name="students", 
        default=1             
    )
    courses = models.ManyToManyField(
        Course, related_name="enrolled_students")
class Profile(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE)
    address = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    bio = models.TextField(null=True, blank=True)
