import os
import mimetypes
from django.db import models
from django.utils.text import slugify

class Folder(models.Model):
    name = models.CharField(max_length=255)
    slug = models.SlugField(unique=True, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            base = slugify(self.name)
            slug = base
            i = 1
            while Folder.objects.filter(slug=slug).exists():
                slug = f"{base}-{i}"
                i += 1
            self.slug = slug
        super().save(*args, **kwargs)


class UploadedFile(models.Model):
    file = models.FileField(upload_to="uploads/")
    display_name = models.CharField(max_length=255, blank=True, null=True)
    folder = models.ForeignKey(Folder, on_delete=models.SET_NULL, null=True, blank=True, related_name="files")
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.display_name or os.path.basename(self.file.name)

    @property
    def filename(self):
        return os.path.basename(self.file.name)

    @property
    def ext(self):
        return os.path.splitext(self.filename)[1].lower()

    @property
    def size_kb(self):
        try:
            return round(self.file.size / 1024, 2)
        except:
            return 0

    @property
    def icon(self):
        ext = self.ext
        if ext in ('.png', '.jpg', '.jpeg', '.gif', '.bmp', '.webp'):
            return '🖼️'
        if ext in ('.pdf',):
            return '📄'
        if ext in ('.mp4', '.mov', '.avi', '.mkv', '.webm'):
            return '🎞️'
        if ext in ('.zip', '.tar', '.gz', '.rar'):
            return '🗜️'
        if ext in ('.txt', '.md', '.py', '.csv', '.json', '.xml'):
            return '📝'
        return '📁'
