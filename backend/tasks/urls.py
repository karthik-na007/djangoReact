from django.urls import path


from . import views
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
    path('tasks/', views.getTasks),
    path('tasks/create/', views.createTask),
    path('tasks/delete/<int:id>/', views.deleteTask),

]
