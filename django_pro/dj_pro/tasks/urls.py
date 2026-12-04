from django.urls import path

from . import views


urlpatterns = [

    path('', views.tasks_lists, name='task_list'),
    
    path('edit/<int:task_id>/', views.edit_tasks, name='edit_task'),

    path('complete/<int:task_id>/', views.complete_task, name='complete_task'),

    path('delete/<int:task_id>/', views.delete_task, name='delete_task')

]