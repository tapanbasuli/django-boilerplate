from django.db import models
from django.utils.text import slugify

class Page(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )

    TEMPLATE_CHOICES = (
        ('pages/default.html', 'Default Template'),
        ('pages/home.html', 'Home Template'),
        ('pages/about.html', 'About Template'),
        ('pages/contact.html', 'Contact Template'),
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    template = models.CharField(max_length=100, choices=TEMPLATE_CHOICES, default='pages/default.html')
    content = models.TextField()
    meta_description = models.CharField(max_length=160, blank=True, help_text="SEO Meta Description")
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class Section(models.Model):
    page = models.ForeignKey(Page, related_name='sections', on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    content = models.TextField(blank=True)
    image = models.ImageField(upload_to='sections/', blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.title} - {self.page.title}"
