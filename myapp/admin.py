from django.contrib import admin
from .models import Contact, LoginEntry

# Register your models here.

admin.site.register(Contact)
admin.site.register(LoginEntry)