from django.db import models
from django.contrib.auth.models import User
from PIL import Image

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    avatar = models.ImageField(default='default.jpg', upload_to='profile_images')
    bio = models.TextField()

    def __str__(self):
        return self.user.username

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if not self.avatar or self.avatar.name == 'default.jpg':
            return

        with Image.open(self.avatar.path) as image:
            if image.height > 100 or image.width > 100:
                image.thumbnail((100, 100))
                image.save(self.avatar.path)
