# silkcity/urls.py

from django.urls import path
from . import views

app_name = 'silkcity'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('products/', views.ProductListView.as_view(), name='products'),
    path('career/', views.CareerView.as_view(), name='career'),
    path('query/', views.QueryCreateView.as_view(), name='query'),
]