from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('category/', views.category, name='category'),
    path('contact/', views.contact, name='contact'),
    path('details/', views.details, name='details'),
    path('article/<slug:slug>/', views.details, name='article_detail'),
    path('category/<slug:slug>/', views.category, name='category_detail'),
    path('latest-news/', views.latest_news, name='latest_news'),
    
]