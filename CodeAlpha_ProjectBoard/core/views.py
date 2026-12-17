from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.db import transaction
from .models import *


def register(request):
    form = UserCreationForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.save())
        return redirect('/')
    return render(request, 'auth.html', {'form':form, 'signup':True})

STAGES = ['Planned','In progress','Done']


@login_required
@transaction.atomic
def home(request,pk=None):
    me = request.user
    projects = me.projects.order_by('-id')
    board = get_object_or_404(projects,pk=pk) if pk else None
    if request.method == 'POST':
        data = request.POST
        title = data.get('title','').strip()
        action = data.get('action')
        if not board:
            if 0<len(title)<=80:
                board = Project.objects.create(owner=me,title=title)
                board.members.add(me)
            else:
                messages.error(request,'Enter a project name.')
                return redirect('/')
        elif action == 'invite' and me == board.owner:
            person = User.objects.filter(username=data.get('username','').strip()).first()
            if person:
                board.members.add(person)
            else:
                messages.error(request,'Ask your teammate to register first. Check the exact username.')
        elif action == 'create' and 0<len(title)<=120:
            Task.objects.create(project=board,title=title,assignee=member(board,data))
        elif action in ('move','note'):
            task = get_object_or_404(board.tasks,pk=number(data.get('task','')))
            body = data.get('body','').strip()
            if action=='move' and data.get('stage') in STAGES:
                task.status = data['stage']
                task.assignee = member(board,data)
                task.save()
            elif action=='note' and 0<len(body)<=500:
                Note.objects.create(task=task,body=body,author=me)
        return redirect(f'/board/{board.pk}/')
    tasks = list(board.tasks.select_related('assignee').prefetch_related('notes__author')) if board else []
    columns = [(stage,[t for t in tasks if t.status==stage]) for stage in STAGES]
    return render(request,'home.html',dict(projects=projects,board=board,columns=columns,stages=STAGES))


def number(value):
    return int(value) if value.isdecimal() and len(value)<19 else 0


def member(board,data):
    return get_object_or_404(board.members,pk=number(data.get('assignee','')))
