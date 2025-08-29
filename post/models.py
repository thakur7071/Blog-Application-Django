from django.db import models

# Create your models here.


class Author(models.Model):
    name=models.CharField(max_length=20)
    age = models.PositiveIntegerField()
    email = models.EmailField(max_length=254)

    def __str__(self):
        return self.name



class Post(models.Model):
    author = models.ForeignKey(Author,on_delete=models.CASCADE)
    title = models.CharField(max_length=20)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.title
    


class Comment(models.Model):
    text = models.TextField()
    date = models.DateTimeField(auto_now=True)
    updated_at = models.DateTimeField(auto_now=True)


    def __str__(self):
        return self.text