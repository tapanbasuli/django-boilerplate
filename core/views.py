from django.shortcuts import render, get_object_or_404
from .models import Page

def index(request):
    return render(request, 'index.html')

def page_detail(request, slug):
    page = get_object_or_404(Page, slug=slug, status='published')
    return render(request, page.template, {'page': page})
