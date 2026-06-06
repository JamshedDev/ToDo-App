from django.shortcuts import get_object_or_404, render,redirect
from todo.models import Task

def home_view(request):
    alldata = Task.objects.filter(is_completed=False).order_by('-updated_at')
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


def task_finish(request,id):
    task=get_object_or_404(Task ,id=id)
    task.is_completed = True
    task.save()
    return redirect('home')

def task_undo(request,id):
    task=get_object_or_404(Task ,id=id)
    task.is_completed = False
    task.save()
    return redirect('home')

def update_view(request,id):
    data=get_object_or_404(Task,id=id)
    
    if request.method == "POST" :
        query=request.POST.get("query")
        if query:
            data.task=query
            data.save()
        return redirect('home')
    return render(request,'update.html',{'data':data})



def delete_view(request,id):
    data=get_object_or_404(Task ,id=id)
    data.delete()
    return redirect('home')


def about_view(request):
    return render(request,'about.html')

def contact_view(request):
    return render(request,'contact.html')
    