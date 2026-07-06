from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required , permission_required
from . import forms
from . import models
from authentification.forms import UploadProfilePhotoForm
from blog.models import Photo
from django.shortcuts import get_object_or_404
from django.forms import formset_factory
from django.db.models import Q
from itertools import chain
from django.core.paginator import Paginator

# Create your views here.
@login_required
def home(request):
    # 1. On récupère toutes les photos et blogs auquel l'utilisateur est abonné pour le flux de droite
    photos = models.Photo.objects.filter( Q(uploader__in=request.user.follows.all()) )
    #blogs = models.Blog.objects.filter( uploader__in=request.user.follows.all()).exclude(blog_in=blogs)
    blogs = models.Blog.objects.filter( contributors__in=request.user.follows.all() )

    blogs_and_photos = sorted(
        chain(blogs, photos),
        key=lambda instance: instance.date_created,
        reverse=True
    )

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
    paginator = Paginator(blogs_and_photos, 6)  # Affiche 6 éléments par page
    
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    context = {
    
        #'profile_form': profile_form,
       
          
         # 'blogs_and_photos': blogs_and_photos,
         'page_obj': page_obj
    }
    return render(request, 'blog/home.html', context=context)

@login_required
def photo_feed(request):
    # 1. On récupère toutes les photos et blogs auquel l'utilisateur est abonné pour le flux de droite
    photos = models.Photo.objects.filter( Q(uploader__in=request.user.follows.all()) )
    
    photos = photos.order_by ('-date_created')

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
        #'photos': photos,
        'profile_form': profile_form,
       # 'blogs': blogs
          
          'photos': photos,
    }
    return render(request, '', context=context)

@login_required
@permission_required('blog.add_photo', raise_exception=True)  # le blog.add.photo = signifie nom de l'app. add(la permission que l'utilisateur peut faire) nom du modele. ces permissions sont créées en django lorque on créé un modèle lorsque tu es dans le fichiers forms.py de l'application  X et il y'a add, change, delete, view. le .photo fait référence au modele sur lequel tu veux faire l'action (permission) , pour voir comment modifier une permission par rapport à utilisateur ou groupe de utilisateur regarde le tuto de openclassrom attribuez des permissions en utilisant les groupes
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
            blog.contributors.add(request.user, through_defaults={'contribution': 'Auteur principal'})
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


@login_required
def follow_users(request):
    form = forms.FollowUsersForm(instance=request.user)
    if request.method == 'POST':
        form = forms.FollowUsersForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('home')
    return render(request, 'blog/follow_users_form.html', context={'form': form})