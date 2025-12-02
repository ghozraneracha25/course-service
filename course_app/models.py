from django.db import models

class Course(models.Model):
    id_cours = models.BigAutoField(primary_key=True)
    name_c = models.CharField(max_length=255)
    instructor = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    schedule = models.CharField(max_length=100)

    def __str__(self):
        return self.name_c


class StudentCourse(models.Model):
    id_studentcours = models.BigAutoField(primary_key=True)
    student_id = models.BigIntegerField()  # <-- correspond à "id" du microservice studentservice
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name="student_courses")

    def __str__(self):
        return f"Student {self.student_id} -> Course {self.course.name_c}"
