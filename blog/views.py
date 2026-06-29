from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from . import forms
from . import models
from authentification.forms import UploadProfilePhotoForm
from blog.models import Photo
from django.shortcuts import get_object_or_404
from django.forms import formset_factory

# Create your views here.
@login_required
def home(request):
    # 1. On récupère toutes les photos et blogs pour le flux de droite
    photos = models.Photo.objects.all()
    blogs = models.Blog.objects.all()
    # 2. On traite le formulaire de modification de la photo de profil
    if request.method == 'POST' and 'change_profile_photo' in request.POST:
        # On passe "instance=request.user" pour écraser l'ancienne photo de l'utilisateur connecté
        profile_form = UploadProfilePhotoForm(request.POST, request.FILES, instance=request.user)
        if profile_form.is_valid():
            profile_form.save()
            return redirect('home')
    else:
        # Si c'est une requête GET, on pré-remplit le formulaire avec les données actuelles de l'utilisateur
        profile_form = UploadProfilePhotoForm(instance=request.user)

    # 3. On envoie le formulaire ET les photos au gabarit HTML
    context = {
        'photos': photos,
        'profile_form': profile_form,
        'blogs': blogs
    }
    return render(request, 'blog/home.html', context=context)

@login_required
def photo_upload(request):
    form = forms.PhotoForm()
    if request.method == 'POST':
        form = forms.PhotoForm(request.POST, request.FILES)
        if form.is_valid():
            photo = form.save(commit=False)
            # set the uploader to the user before saving the model
            photo.uploader = request.user
            # now we can save
            photo.save()
            return redirect('home')
    return render(request, 'blog/photo_upload.html', context={'form': form})

@login_required
def create_multiple_photos(request):
    PhotoFormSet = formset_factory(forms.PhotoForm, extra=5)
    formset = PhotoFormSet()
    if request.method == 'POST':
        formset = PhotoFormSet(request.POST, request.FILES)
        if formset.is_valid():
            for form in formset:
                if form.cleaned_data:
                    photo = form.save(commit=False)
                    photo.uploader = request.user
                    photo.save()
            return redirect('home')
    return render(request, 'blog/create_multiple_photos.html', {'formset': formset})



@login_required
def blog_and_photo_upload(request):
    blog_form = forms.BlogForm()
    photo_form = forms.PhotoForm()

    if request.method == 'POST':
        blog_form = forms.BlogForm(request.POST)
        photo_form = forms.PhotoForm(request.POST, request.FILES)
        
        if all([blog_form.is_valid(), photo_form.is_valid()]):
            photo = photo_form.save(commit=False)
            photo.uploader = request.user
            photo.save()
            
            blog = blog_form.save(commit=False)
            blog.author = request.user
            blog.photo = photo
            blog.save()
            return redirect('home')

    # Ces deux lignes sont maintenant correctement alignées en arrière (hors du bloc if)
    context = {
        'blog_form': blog_form,
        'photo_form': photo_form, 
    }
    return render(request, 'create_blog_post.html', context=context)


@login_required
def view_blog(request, blog_id):
    blog = get_object_or_404(models.Blog, id=blog_id)
    return render(request, 'blog/blog.html', {'blog': blog})