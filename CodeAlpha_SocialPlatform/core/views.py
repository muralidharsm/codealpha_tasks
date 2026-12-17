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

def home(request,pk=None):
    person = get_object_or_404(User, pk=pk) if pk else None
    posts = Post.objects.select_related('author').prefetch_related('likes','comments__author').order_by('-id')
    if person:
        posts = posts.filter(author=person)
    elif request.GET.get('feed') == 'following' and request.user.is_authenticated:
        posts = posts.filter(author__profile__followers=request.user)
    return render(request,'home.html',dict(posts=posts,person=person,people=User.objects.order_by('username')))


@login_required
@require_POST
def write(request):
    data, me = request.POST, request.user
    action = data.get('action')
    body = data.get('body','').strip()
    pk = data.get('id','')
    if action == 'bio' and len(body)<=180:
        Profile.objects.update_or_create(owner=me,defaults={'bio':body})
        return redirect(f'/profile/{me.pk}/')
    if action == 'post' and 0<len(body)<=600:
        Post.objects.create(author=me,body=body)
    elif pk.isdecimal() and len(pk)<19:
        if action == 'follow':
            target = get_object_or_404(User,pk=pk)
            if me != target:
                followers = Profile.objects.get_or_create(owner=target)[0].followers
                toggle(followers,me)
            return redirect(f'/profile/{pk}/')
        post = get_object_or_404(Post,pk=pk)
        if action == 'like':
            toggle(post.likes,me)
        elif action == 'reply' and 0<len(body)<=240:
            Comment.objects.create(author=me,post=post,body=body)
        return redirect('/#p'+pk)
    else:
        messages.error(request,'Enter a message within the character limit.')
    return redirect('/')


def toggle(group,user):
    if group.filter(pk=user.pk).exists():
        group.remove(user)
    else:
        group.add(user)
