from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from . import forms
from . import models
from authentification.forms import UploadProfilePhotoForm
from blog.models import Photo
# Create your views here.
@login_required
def home(request):
    # 1. On récupère toutes les photos pour le flux de droite
    photos = models.Photo.objects.all()
    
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