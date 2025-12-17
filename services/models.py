from django.db import models
from django.utils.text import slugify

class Service(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    short_description = models.TextField(max_length=500, help_text="Brief summary for list view")
    content = models.TextField(blank=True, help_text="Full service details")
    icon = models.ImageField(upload_to='services/icons/', blank=True, null=True, help_text="Icon for the service card")
    image = models.ImageField(upload_to='services/images/', blank=True, null=True, help_text="Main image for details page")
    is_active = models.BooleanField(default=True)
    order = models.PositiveIntegerField(default=0, help_text="Order in which services appear (lower numbers first)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['order', 'title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
