from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class User(AbstractUser):

    CREATOR = 'CREATOR'
    SUBSCRIBER = 'SUBSCRIBER'

    ROLE_CHOICES = (
            (CREATOR, 'Créateur'),
            (SUBSCRIBER, 'Abonné'),
        )

    profile_photo = models.ImageField(upload_to='profile_photos/', blank=True, null=True, verbose_name='Photo de profil')
    role = models.CharField(max_length=30, choices=ROLE_CHOICES, verbose_name='Rôle')

    follows = models.ManyToManyField(
        'self',
        limit_choices_to={'role': CREATOR},
        symmetrical=False,
        verbose_name='suit le',
    ) # la creation de la relation ( chant) plusieurs à plusieurs le self car on resste dans la table User, limit_choices_to ( defini quel type de user pourront etre suivi), symmetrical = false signifie que un utilisateur "abonné" peut suivre un utilisateur "createur" sans que ce dernier le suive en retour