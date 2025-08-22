from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import Task
from .forms import TaskForm
from datetime import date
from django.core.paginator import Paginator

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('task-list')
    else:
        form = UserCreationForm()
    return render(request, 'todo_app/signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('task-list')
    else:
        form = AuthenticationForm()
    return render(request, 'todo_app/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def task_list(request):
    tasks = Task.objects.filter(user=request.user)

    status_filter = request.GET.get('status')
    priority_filter = request.GET.get('priority')

    if status_filter in ['pending', 'completed']:
        tasks = tasks.filter(status=status_filter)
    if priority_filter in ['low', 'medium', 'high']:
        tasks = tasks.filter(priority=priority_filter)

    tasks = tasks.order_by('due_date', 'created_at')

    paginator = Paginator(tasks, 10)  # 10 tasks per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    today = date.today()

    return render(request, 'todo_app/task_list.html', {'page_obj': page_obj, 'today': today})

@login_required
def task_create(request):
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect('task-list')
    else:
        form = TaskForm()
    return render(request, 'todo_app/task_form.html', {'form': form, 'title': 'Add New Task'})

@login_required
def task_update(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task-list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'todo_app/task_form.html', {'form': form, 'title': 'Edit Task'})

@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if request.method == 'POST':
        task.delete()
        return redirect('task-list')
    return render(request, 'todo_app/task_confirm_delete.html', {'task': task})

@login_required
def task_toggle_status(request, pk):
    task = get_object_or_404(Task, pk=pk, user=request.user)
    if task.status == 'pending':
        task.status = 'completed'
    else:
        task.status = 'pending'
    task.save()
    return redirect('task-list')
import requests
from django.shortcuts import render

@login_required
def api_demo(request):
    # Fetch top 5 todos from JSONPlaceholder API
    response = requests.get('https://jsonplaceholder.typicode.com/todos?_limit=5')
    if response.status_code == 200:
        todos = response.json()
    else:
        todos = []
    return render(request, 'todo_app/api_demo.html', {'todos': todos})
