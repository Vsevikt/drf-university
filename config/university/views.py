from django.shortcuts import render

# Create your views here.

from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action

from .serializers import (
    StudentSerializer,
    TeacherSerializer,
    DepartmentSerializer,
    CourseSerializer,
    EnrollmentSerializer
)

from .services.student_service import StudentService
from .services.teacher_service import TeacherService
from .services.department_service import DepartmentService
from .services.course_service import CourseService
from .services.enrollment_service import EnrollmentService

# STUDENT
class StudentViewSet(viewsets.ModelViewSet):

    serializer_class = StudentSerializer

    def get_queryset(self):
        return StudentService.get_all()

    def perform_create(self, serializer):
        StudentService.create(serializer.validated_data)

    def perform_update(self, serializer):
        StudentService.update(
            self.get_object().id,
            serializer.validated_data
        )

    def perform_destroy(self, instance):
        StudentService.delete(instance.id)


# TEACHER
class TeacherViewSet(viewsets.ModelViewSet):

    serializer_class = TeacherSerializer

    def get_queryset(self):
        return TeacherService.get_all()

    def perform_create(self, serializer):
        TeacherService.create(serializer.validated_data)

    def perform_update(self, serializer):
        TeacherService.update(
            self.get_object().id,
            serializer.validated_data
        )

    def perform_destroy(self, instance):
        TeacherService.delete(instance.id)


# DEPARTMENT
class DepartmentViewSet(viewsets.ModelViewSet):

    serializer_class = DepartmentSerializer

    def get_queryset(self):
        return DepartmentService.get_all()

    def perform_create(self, serializer):
        DepartmentService.create(serializer.validated_data)

    def perform_update(self, serializer):
        DepartmentService.update(
            self.get_object().id,
            serializer.validated_data
        )

    def perform_destroy(self, instance):
        DepartmentService.delete(instance.id)


# COURSE
class CourseViewSet(viewsets.ModelViewSet):

    serializer_class = CourseSerializer

    def get_queryset(self):
        queryset = CourseService.get_all()

        department_id = self.request.query_params.get('department')
        search = self.request.query_params.get('search')

        if department_id:
            queryset = queryset.filter(
                department_id=department_id
            )

        if search:
            queryset = CourseService.search(search)

        return queryset

    def perform_create(self, serializer):
        CourseService.create(serializer.validated_data)

    def perform_update(self, serializer):
        CourseService.update(
            self.get_object().id,
            serializer.validated_data
        )

    def perform_destroy(self, instance):
        CourseService.delete(instance.id)


# ENROLLMENT
class EnrollmentViewSet(viewsets.ModelViewSet):

    serializer_class = EnrollmentSerializer

    def get_queryset(self):
        return EnrollmentService.get_all()

    def perform_create(self, serializer):
        EnrollmentService.create(serializer.validated_data)

    def perform_destroy(self, instance):
        EnrollmentService.delete(instance.id)

    @action(detail=True, methods=['patch'])
    def set_grade(self, request, pk=None):

        enrollment = EnrollmentService.set_grade(
            pk,
            request.data.get('grade')
        )

        return Response(
            EnrollmentSerializer(enrollment).data
        )

    @action(detail=True, methods=['patch'])
    def set_status(self, request, pk=None):

        enrollment = EnrollmentService.set_status(
            pk,
            request.data.get('status')
        )

        return Response(
            EnrollmentSerializer(enrollment).data
        )

