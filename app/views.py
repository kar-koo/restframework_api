from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Student

class StudentAPI(APIView):

    def get(self, request):
        all_students = Student.objects.all()

        student_list = []
        for s in all_students:
            student_list.append({
                "name": s.name,
                "age": s.age,
            })

        return Response(student_list,)

    def post(self, request):
        name = request.data.get('name')
        age = request.data.get('age')

        # if not name or not age:
        #     return Response(
        #         {"error": "name and age are required"},
        #         status=status.HTTP_400_BAD_REQUEST
        #     )

        Student.objects.create(
            name=name,
            age=age
        )

        return Response(
            {"message": "New student created"},
            # status=status.HTTP_201_CREATED
        )
