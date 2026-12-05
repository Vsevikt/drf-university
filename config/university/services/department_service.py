from ..models import Department


class DepartmentService:

    @staticmethod
    def get_all():
        return Department.objects.all()

    @staticmethod
    def get_by_id(department_id):
        return Department.objects.get(id=department_id)

    @staticmethod
    def create(data):
        return Department.objects.create(**data)

    @staticmethod
    def update(department_id, data):
        department = Department.objects.get(id=department_id)

        for key, value in data.items():
            setattr(department, key, value)

        department.save()
        return department

    @staticmethod
    def delete(department_id):
        Department.objects.get(id=department_id).delete()

    @staticmethod
    def get_teachers(department_id):
        return Department.objects.get(id=department_id).teachers.all()
