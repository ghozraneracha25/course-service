from rest_framework import viewsets
from .models import Course, StudentCourse
from .serializers import CourseSerializer, StudentCourseSerializer
from rest_framework import filters

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    filter_backends = [filters.SearchFilter]
    search_fields = ['name_c', 'instructor', 'category']

class StudentCourseViewSet(viewsets.ModelViewSet):
    queryset = StudentCourse.objects.all()
    serializer_class = StudentCourseSerializer
    filterset_fields = ['course', 'student_id']  # permet de filtrer par course ou student
