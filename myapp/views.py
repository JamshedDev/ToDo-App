from django.shortcuts import render,redirect
from todo.models import Task

def home_view(request):
    alldata = Task.objects.filter(is_completed=False).order_by('-created_at')
    completed_task = Task.objects.filter(is_completed=True).order_by('-created_at')
    if request.method == "POST":
        task = request.POST.get("q")
        Task.objects.create(task=task)
        return redirect("home")

    context = {
        'alldata': alldata,
        'completed_task': completed_task
    }

    return render(request, 'base.html', context)

def add_task(request):
    if request.method == "POST":
        task = request.POST.get("q")
        Task.objects.create(task=task)
        return redirect("home")
    return render(request,'base.html')