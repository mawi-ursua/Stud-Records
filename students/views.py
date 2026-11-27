from django.db.models import Q
from django.shortcuts import render, get_object_or_404
from .models import Student


def student_list(request, pk=None):
    q = request.GET.get('q', '').strip()
    students = Student.objects.all()

    if q:
        students = students.filter(Q(name__icontains=q) | Q(student_id__icontains=q))

    if pk:
        selected = get_object_or_404(Student, pk=pk)
    else:
        selected = students.first()   # auto-select first student

    context = {
        'students': students,
        'selected': selected,
        'q': q,
        'total': Student.objects.count(),
    }
    return render(request, 'students/student_list.html', context)