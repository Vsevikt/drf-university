from ..models import Enrollment


class EnrollmentService:

    @staticmethod
    def get_all():
        return Enrollment.objects.all()

    @staticmethod
    def get_by_id(enrollment_id):
        return Enrollment.objects.get(id=enrollment_id)

    @staticmethod
    def create(data):
        return Enrollment.objects.create(**data)

    @staticmethod
    def set_grade(enrollment_id, grade):
        enrollment = Enrollment.objects.get(id=enrollment_id)
        enrollment.grade = grade
        enrollment.save()
        return enrollment

    @staticmethod
    def set_status(enrollment_id, status):
        enrollment = Enrollment.objects.get(id=enrollment_id)
        enrollment.status = status
        enrollment.save()
        return enrollment

    @staticmethod
    def delete(enrollment_id):
        Enrollment.objects.get(id=enrollment_id).delete()
