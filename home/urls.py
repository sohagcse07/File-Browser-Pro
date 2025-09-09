from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("folder/create/", views.create_folder, name="create_folder"),
    path("file/<int:pk>/delete/", views.delete_file, name="delete_file"),
    path("file/<int:pk>/rename/", views.rename_file, name="rename_file"),
]
