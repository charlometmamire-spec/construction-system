from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, get_object_or_404, redirect
from .models import Project
from .forms import ProjectForm
from django.contrib.auth.decorators import login_required


# 🔐 DASHBOARD (NEW - MAIN PAGE)
@login_required
def dashboard(request):
    total = Project.objects.count()
    completed = Project.objects.filter(status__iexact='completed').count()
    ongoing = Project.objects.filter(status__iexact='ongoing').count()
    pending = Project.objects.filter(status__iexact='pending').count()

    return render(request, 'projects/dashboard.html', {
        'total': total,
        'completed': completed,
        'ongoing': ongoing,
        'pending': pending
    })


# 📋 PROJECT LIST
@login_required
def project_list(request):
    projects = Project.objects.all()
    return render(request, 'projects/project_list.html', {'projects': projects})


# ➕ ADD PROJECT
@login_required
def add_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm()

    return render(request, 'projects/add_project.html', {'form': form})


# ✏️ EDIT PROJECT
@login_required
def edit_project(request, id):
    project = get_object_or_404(Project, id=id)

    if request.method == 'POST':
        form = ProjectForm(request.POST, request.FILES, instance=project)
        if form.is_valid():
            form.save()
            return redirect('project_list')
    else:
        form = ProjectForm(instance=project)

    return render(request, 'projects/edit_project.html', {'form': form})


# ❌ DELETE PROJECT
@login_required
def delete_project(request, id):
    project = get_object_or_404(Project, id=id)
    project.delete()
    return redirect('project_list')


# 🔐 LOGIN
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('dashboard')  # 🔥 IMPORTANT CHANGE
    else:
        form = AuthenticationForm()

    return render(request, 'projects/login.html', {'form': form})


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')