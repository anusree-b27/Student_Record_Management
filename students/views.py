from django.contrib import messages
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def student_list(request):
    students = Student.objects.all()
    query = request.GET.get("q", "").strip()

    if query:
        students = students.filter(
            Q(student_name__icontains=query) | Q(roll_number__icontains=query)
        )

    context = {
        "students": students,
        "total_students": Student.objects.count(),
        "total_count": Student.objects.count(),
        "query": query,
    }
    return render(request, "students/student_list.html", context)


def add_student(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Student added successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm()

    return render(request, "students/add_student.html", {"form": form})


def edit_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Student updated successfully.")
            return redirect("student_list")
        messages.error(request, "Please correct the errors below.")
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "students/edit_student.html",
        {"form": form, "student": student},
    )


def delete_student(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    if request.method == "POST":
        student.delete()
        messages.success(request, "Student deleted successfully.")
        return redirect("student_list")

    messages.error(request, "Students can only be deleted using POST.")
    return redirect("student_list")
