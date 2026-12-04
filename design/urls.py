from django.urls import path
from django.contrib.auth.views import LogoutView
from .views import IndexView, RegisterView, CustomLoginView, ProfileView, ApplicationCreateView, ApplicationDeleteView

urlpatterns = [
    path('', IndexView.as_view(), name='index'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(next_page='index'), name='logout'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('applications/create/', ApplicationCreateView.as_view(), name='application_create'),
    path('applications/<int:pk>/delete/', ApplicationDeleteView.as_view(), name='application_delete'),
]
