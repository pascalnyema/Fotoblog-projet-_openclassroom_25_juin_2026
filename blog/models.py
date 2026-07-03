from django.db import models
from django.conf import settings
from PIL import Image
# Create your models here.

class Photo(models.Model):
    image = models.ImageField()
    caption = models.CharField(max_length=128, blank=True)
    uploader = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    date_created = models.DateTimeField(auto_now_add=True)
    
    IMAGE_MAX_SIZE = ( 850, 850)

    def resize_image(self):                            # cette fonction me permet de redefinir la taille de chaque image enregistré dans la bdd
        image = Image.open(self.image)
        image.thumbnail(self.IMAGE_MAX_SIZE)
        image.save(self.image.path)

    def save(self, *args, **kwargs):                    # ici je redefeni la methode save() de la class photo pour qu'à chaque fois qu'il y aura une sauvegarde d'une nouvelle image qu'elle soit en même temps redimensieonner grace à la fonction plus haut
        super().save(*args, **kwargs)
        self.resize_image()

class Blog(models.Model):
    photo = models.ForeignKey(Photo, null=True, on_delete=models.SET_NULL, blank=True)
    title = models.CharField(max_length=128)
    content = models.CharField(max_length=5000)
   # author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE,null=True)
    date_created = models.DateTimeField(auto_now_add=True)
    starred = models.BooleanField(default=False)
    
    contributors = models.ManyToManyField(settings.AUTH_USER_MODEL, through='BlogContributor',  related_name='contributions')

class BlogContributor(models.Model):
    contributor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE)
    contribution = models.CharField(max_length=255, blank=True)
    
    class Meta:
        unique_together = ('contributor', 'blog')