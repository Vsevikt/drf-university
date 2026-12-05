from ..models import Course


class CourseService:

    @staticmethod
    def get_all():
        return Course.objects.all()

    @staticmethod
    def get_by_id(course_id):
        return Course.objects.get(id=course_id)

    @staticmethod
    def create(data):
        return Course.objects.create(**data)

    @staticmethod
    def update(course_id, data):
        course = Course.objects.get(id=course_id)

        for key, value in data.items():
            setattr(course, key, value)

        course.save()
        return course

    @staticmethod
    def delete(course_id):
        Course.objects.get(id=course_id).delete()

    @staticmethod
    def get_by_department(department_id):
        return Course.objects.filter(department_id=department_id)

    @staticmethod
    def search(name):
        return Course.objects.filter(name__icontains=name)

    @staticmethod
    def get_students(course_id):
        return Course.objects.get(id=course_id).enrollments.all()
