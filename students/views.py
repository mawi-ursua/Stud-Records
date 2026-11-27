from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .forms import AdminSignUpForm
from .models import Student


@login_required
def student_list(request, pk=None):
    q = request.GET.get('q', '').strip()
    students = Student.objects.all()

    if q:
        students = students.filter(Q(name__icontains=q) | Q(student_id__icontains=q))

    if pk:
        selected = get_object_or_404(Student, pk=pk)
    else:
        selected = students.first()

    context = {
        'students': students,
        'selected': selected,
        'q': q,
        'total': Student.objects.count(),
    }
    return render(request, 'students/student_list.html', context)


def register(request):
    if request.user.is_authenticated:
        return redirect('student_list')

    if request.method == 'POST':
        form = AdminSignUpForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Admin account created. You can now sign in.")
            return redirect('login')
    else:
        form = AdminSignUpForm()

    return render(request, 'students/register.html', {'form': form})