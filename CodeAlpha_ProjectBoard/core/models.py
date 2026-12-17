from django.db import models
from django.contrib.auth.models import User

class Project(models.Model):
    title = models.CharField(max_length=80)
    owner = models.ForeignKey(User,on_delete=models.CASCADE)
    members = models.ManyToManyField(User,related_name='projects')


class Task(models.Model):
    project = models.ForeignKey(Project,related_name='tasks',on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    assignee = models.ForeignKey(User,on_delete=models.PROTECT)
    status = models.CharField(max_length=16,default='Planned')


class Note(models.Model):
    task = models.ForeignKey(Task,related_name='notes',on_delete=models.CASCADE)
    body = models.CharField(max_length=500)
    author = models.ForeignKey(User,on_delete=models.CASCADE)
    created = models.DateTimeField(auto_now_add=True)
