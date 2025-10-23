from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.views.decorators.http import require_POST
from .models import Teacher
from .forms import TeacherForm


# ------------------------------
# Admin Login View
# ------------------------------
def admin_login(request):
    if request.user.is_authenticated:
        return redirect('admins_page')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('admins_page')
    else:
        form = AuthenticationForm()

    return render(request, 'teachers/login.html', {'form': form})


# ------------------------------
# Admins Dashboard Page
# ------------------------------
@login_required
def admins_page(request):
    teachers = Teacher.objects.all()

    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admins_page')
    else:
        form = TeacherForm()

    return render(request, 'teachers/admins.html', {
        'form': form,
        'teachers': teachers
    })


# ------------------------------
# Admin Logout (POST only)
# ------------------------------
@require_POST
def admin_logout(request):
    logout(request)
    return redirect('admin_login')



