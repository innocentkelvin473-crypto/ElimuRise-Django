from django.urls import path
from . import views


urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('academy/', views.academy, name='academy'),
    path('academy/<int:course_id>/', views.course_detail, name='course_detail'),
    path('media/', views.media, name='media'),
    path('opportunities/', views.opportunities, name='opportunities'),
    path('elimu-cares/', views.elimu_cares, name='elimu_cares'),
    path('contact/', views.contact, name='contact'),
]