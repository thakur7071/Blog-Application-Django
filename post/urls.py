from django.urls import path

from .import views

urlpatterns = [
    path("",views.all_post,name="all-post"),
    path("addauthor/",views.add_author,name="add-author"),
    path("addpost/",views.add_post,name="add-post"),
    path("viewpost/<int:pk>/",views.view_post,name="view-post"),
    path("editpost/<int:pk>/",views.edit_post,name="edit-post"),
    path("deletepost/<int:pk>/",views.delete_post,name="delete-post"),
]
