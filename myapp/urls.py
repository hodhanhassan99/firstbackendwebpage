from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('contact/', views.contact, name='contact'),
    path('contact/submit/', views.contact_view, name='my_contact'),
    path('login/', views.login, name='login'),
    path('login/submit/', views.LoginEntry_view, name='login_submit'),

]
