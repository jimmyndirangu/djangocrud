from django.urls import path
from .import views

urlpatterns=[
    path('', views.index, name='index'),
    path('insert', views.insertdata, name='insert'),
    path('update/<int:id>', views.updatedata, name='update'),
    path('delete/<int:id>', views.delete, name='delete')
    

]