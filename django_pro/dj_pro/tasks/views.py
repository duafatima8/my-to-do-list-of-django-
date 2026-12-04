from django.shortcuts import render, redirect, get_object_or_404

from .models import Task
from .forms import Taskform

def tasks_lists(request):

    tasks = Task.objects.all().order_by('created_at')

    if request.method == 'POST':

        form = Taskform(request.POST)

        if form.is_valid():
            form.save()
            return redirect('task_list')

    else:
        form = Taskform()

    return render(request, 'tasks/task_list.html',{
        'tasks': tasks,
        'form': form
    })


def edit_tasks(request, task_id):

    task = get_object_or_404(Task, id=task_id)

    if request.method == 'POST':
    
            form = Taskform(request.POST, instance=task)
    
            if form.is_valid():
                form.save()
                return redirect('task_list')
    
    else:
            form = Taskform(instance=task)
    
    return render(request, 'tasks/task_list.html',{
            'tasks': Task.objects.all().order_by('-created_at'),
            'form': form,
            'editing_task' : task
    })

def complete_task(request, task_id):

     if request.method =='POST':
          
          task = get_object_or_404(Task, id=task_id)
          
          task.completed = not task.completed 

          task.save()

     return redirect('task_list')

def delete_task(request, task_id):
     
     if request.method == 'POST':

          task = get_object_or_404(Task, id=task_id)
          
          task.delete()

     return redirect('task_list')