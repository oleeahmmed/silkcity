# silkcity/views.py

from django.views.generic import TemplateView, ListView, CreateView
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Industry, Product, Client, Career, Query
from .forms import CareerForm, QueryForm


class HomeView(TemplateView):
    """Home page view"""
    template_name = 'silkcity/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['industries'] = Industry.objects.all()
        context['featured_products'] = Product.objects.filter(is_featured=True)[:4]
        context['clients'] = Client.objects.all()
        context['query_form'] = QueryForm()
        return context


class ProductListView(ListView):
    """Products listing page with search and filter"""
    model = Product
    template_name = 'silkcity/product.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = super().get_queryset()
        search = self.request.GET.get('search')
        category = self.request.GET.get('category')
        
        if search:
            queryset = queryset.filter(name__icontains=search) | queryset.filter(cas_number__icontains=search)
        if category:
            queryset = queryset.filter(category=category)
        
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['query_form'] = QueryForm()
        context['categories'] = Product.objects.values_list('category', flat=True).distinct().order_by('category')
        return context


class CareerView(CreateView):
    """Career application page"""
    model = Career
    form_class = CareerForm
    template_name = 'silkcity/career.html'
    success_url = reverse_lazy('silkcity:career')

    def form_valid(self, form):
        messages.success(self.request, 'Your application has been submitted successfully!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)


class QueryCreateView(CreateView):
    """Query/Contact form submission"""
    model = Query
    form_class = QueryForm
    success_url = reverse_lazy('silkcity:home')

    def form_valid(self, form):
        messages.success(self.request, 'Your query has been submitted successfully! We will get back to you soon.')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors in the form.')
        return super().form_invalid(form)

    def get(self, request, *args, **kwargs):
        # Redirect GET requests to home page
        from django.shortcuts import redirect
        return redirect('silkcity:home')