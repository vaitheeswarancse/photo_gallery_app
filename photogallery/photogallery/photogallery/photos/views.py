from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.db.models import Q
from .models import Photo
from .forms import PhotoForm

def home(request):
    photos = Photo.objects.filter(deleted=False)
    query = request.GET.get('q')
    if query:
        photos = photos.filter(
            Q(title__icontains=query) |
            Q(description__icontains=query) |
            Q(tags__icontains=query)
        )
    return render(request, 'photos/home.html', {'photos': photos, 'query': query or ''})

@login_required
def upload_image(request):
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            photo.user = request.user
            photo.save()
            return redirect('home')
    else:
        form = PhotoForm()
    return render(request, 'photos/upload.html', {'form': form})

@login_required
def edit_image(request, id):
    photo = get_object_or_404(Photo, id=id)
    if not (request.user.is_superuser or photo.user == request.user):
        return redirect('home')
    if request.method == 'POST':
        form = PhotoForm(request.POST, request.FILES, instance=photo)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PhotoForm(instance=photo)
    return render(request, 'photos/upload.html', {'form': form})

@login_required
def delete_image(request, id):
    photo = get_object_or_404(Photo, id=id)
    if request.user.is_superuser:
        photo.deleted = True
        photo.save()
    return redirect('home')

def signup_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})
