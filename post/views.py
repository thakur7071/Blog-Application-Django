from django.shortcuts import render,redirect

from .models import Author,Post
from .forms import AuthorForm,PostForm,EditForm,CommentForm

# Create your views here.



def add_author(request):
    if request.method =="POST":
        form = AuthorForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("add-author")
    author = AuthorForm()
    return render(request,"post/addauthor.html",{"author":author})


def add_post(request):
    if request.method == "POST":
        form = PostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("all-post")
    post = PostForm()
    return render(request,"post/addpost.html",{"post":post})

def all_post(request):
    posts = Post.objects.all()
    return render(request,"post/allposts.html",{"posts":posts})


def view_post(request,pk):
    post = Post.objects.get(id=pk)
    return render(request,"post/viewpost.html",{"post":post})


def edit_post(request,pk):
    post = Post.objects.get(id=pk)
    if request.method == "POST":
        form = EditForm(request.POST,instance=post)
        if form.is_valid():
            form.save()
            return redirect("all-post")
    editpost =EditForm(instance=post)
    return render(request,"post/editpost.html",{"editpost":editpost, "post":post})


def delete_post(request,pk):
    deletepost = Post.objects.get(id=pk)
    deletepost.delete()
    return redirect("all-post")



def comment(request):
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('view-post')
    form = CommentForm()
    return render(request,"post/comment.html",{"form":form})