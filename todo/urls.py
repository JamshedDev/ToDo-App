from django.urls import path
from myapp import views


urlpatterns=[
    path('',views.home_view,name='home'),
    path('add_task/',views.add_task,name='addtask')
]