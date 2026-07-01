from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

class LoginForm(forms.Form):
    username = forms.CharField(max_length=59,label='nom d"utilisateur')
    password = forms.CharField(max_length=63, widget= forms.PasswordInput, label = 'mot de passe') 


class SignupForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ('username', 'email', 'first_name', 'last_name', 'role')  

User = get_user_model()

class UploadProfilePhotoForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['profile_photo']


