# blog/forms.py
from django import forms

from . import models
from django.contrib.auth import get_user_model

User = get_user_model()

class PhotoForm(forms.ModelForm):
    class Meta:
        model = models.Photo
        fields = ['image', 'caption']

class BlogForm (forms.ModelForm):
    class Meta:
        model = models.Blog
        fields =['title', 'content']        

class FollowUsersForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['follows']    # creation du formulaire followers qui herite ces champs de user. l'app authentification.        