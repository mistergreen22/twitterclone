from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse, HttpResponseForbidden
from .models import Post, Like
from .forms import PostForm, SignUpForm

def register(request):
    if request.user.is_authenticated:
        return redirect('feed')
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('feed')
    else:
        form = SignUpForm()
    return render(request, 'register.html', {'form': form})

@login_required
def feed(request):
    posts = Post.objects.select_related('author').prefetch_related('likes').all()
    form = PostForm()
    return render(request, 'feed.html', {'posts': posts, 'form': form})

@login_required
def create_post(request):
    if request.method != 'POST':
        return HttpResponseForbidden('POST only')
    form = PostForm(request.POST, request.FILES)
    if form.is_valid():
        p = form.save(commit=False)
        p.author = request.user
        p.save()
    return redirect('feed')

@login_required
def toggle_like(request, post_id):
    if request.method != 'POST':
        return HttpResponseForbidden('POST only')
    post = get_object_or_404(Post, id=post_id)
    like, created = Like.objects.get_or_create(user=request.user, post=post)
    if not created:
        like.delete()
        liked = False
    else:
        liked = True
    return JsonResponse({'liked': liked, 'count': post.likes.count()})
