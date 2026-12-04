from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import (
    IndexView, RegisterView, CustomLoginView, ProfileView,
    ApplicationCreateView, ApplicationDeleteView,
    AdminApplicationListView, ApplicationStatusUpdateView,
    CategoryListView, CategoryCreateView, CategoryDeleteView
)

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='index'), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('applications/create/', ApplicationCreateView.as_view(), name='application_create'),
    path('applications/<int:pk>/delete/', ApplicationDeleteView.as_view(), name='application_delete'),
    path('manage/applications/', AdminApplicationListView.as_view(), name='admin_applications'),
    path('manage/applications/<int:pk>/status/', ApplicationStatusUpdateView.as_view(), name='change_status'),
    path('manage/categories/', CategoryListView.as_view(), name='category_list'),
    path('manage/categories/add/', CategoryCreateView.as_view(), name='category_add'),
    path('manage/categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category_delete'),
]
