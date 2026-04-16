from django.shortcuts import render
from django.views.generic import TemplateView, ListView, DetailView
from .models import Property

class AboutView(TemplateView):
    template_name = 'about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['name'] = 'angel'
        return context

class PropertyListView(ListView):
    model = Property
    template_name = 'PropertyList.html'
    ordering = ['price']
    paginate_by = 10

class PropertyDetailView(DetailView):
    model = Property
    template_name = 'Details.html'
    conext_object_name = 'post'
    

# Create your views here.
