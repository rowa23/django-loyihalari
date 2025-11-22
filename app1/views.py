from django.shortcuts import render, redirect, get_object_or_404
from .models import OTM, Guruh, Student
from .forms import OTMForm, GuruhForm, StudentForm


# ---------- OTM ----------
def otm_list(request):
    items = OTM.objects.all()
    return render(request, "otm_list.html", {"items": items})


def otm_create(request):
    form = OTMForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("otm_list")
    return render(request, "form.html", {"form": form})


def otm_update(request, pk):
    item = get_object_or_404(OTM, pk=pk)
    form = OTMForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("otm_list")
    return render(request, "form.html", {"form": form})


def otm_delete(request, pk):
    item = get_object_or_404(OTM, pk=pk)
    item.delete()
    return redirect("otm_list")


# ---------- Guruh ----------
def guruh_list(request):
    items = Guruh.objects.all()
    return render(request, "guruh_list.html", {"items": items})


def guruh_create(request):
    form = GuruhForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("guruh_list")
    return render(request, "form.html", {"form": form})


def guruh_update(request, pk):
    item = get_object_or_404(Guruh, pk=pk)
    form = GuruhForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("guruh_list")
    return render(request, "form.html", {"form": form})


def guruh_delete(request, pk):
    item = get_object_or_404(Guruh, pk=pk)
    item.delete()
    return redirect("guruh_list")


# ---------- Student ----------
def student_list(request):
    items = Student.objects.all()
    return render(request, "student_list.html", {"items": items})


def student_create(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "form.html", {"form": form})


def student_update(request, pk):
    item = get_object_or_404(Student, pk=pk)
    form = StudentForm(request.POST or None, instance=item)
    if form.is_valid():
        form.save()
        return redirect("student_list")
    return render(request, "form.html", {"form": form})


def student_delete(request, pk):
    item = get_object_or_404(Student, pk=pk)
    item.delete()
    return redirect("student_list")
