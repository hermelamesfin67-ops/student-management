from django.http import JsonResponse
from .models import Student

def student_list(request):
    # Fetch data as a list of dictionaries instead of model instances
    students = list(Student.objects.values()) 

    # Set safe=False because we are passing a list, not a dictionary
    return JsonResponse(students, safe=False)
