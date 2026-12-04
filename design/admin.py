from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, Category, Application

admin.site.register(CustomUser, UserAdmin)
admin.site.register(Category)
admin.site.register(Application)
