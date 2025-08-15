from django.db import models

class Note(models.Model):
    text = models.TextField()
    image = models.ImageField(upload_to='note_images/')
    upload_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Note on {self.upload_date:%Y-%m-%d}'
