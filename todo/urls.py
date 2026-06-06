from django.urls import path
from myapp import views


urlpatterns=[
    path('',views.home_view,name='home'),
    path('add_task/',views.add_task,name='addtask'),
    path('task_finish/<int:id>',views.task_finish,name='task_finish'),
    path('task_undo/<int:id>',views.task_undo,name='task_undo'),
    path('update/<int:id>/',views.update_view,name='update'),
    path('delete/<int:id>/',views.delete_view,name='delete'),
    path('about',views.about_view,name='about'),
    path('contact',views.contact_view,name='contact')
]