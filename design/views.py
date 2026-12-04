from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, TemplateView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Application
from .forms import RegistrationForm

class IndexView(ListView):
    model = Application
    template_name = 'design/index.html'
    context_object_name = 'completed_apps'

    def get_queryset(self):
        return Application.objects.filter(status='completed').order_by('-created_at')[:4]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['in_progress_count'] = Application.objects.filter(status='in_progress').count()
        return context

class RegisterView(CreateView):
    form_class = RegistrationForm
    template_name = 'design/register.html'
    success_url = reverse_lazy('login')

class CustomLoginView(LoginView):
    template_name = 'design/login.html'

    def get_success_url(self):
        return reverse_lazy('profile')

class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'design/profile.html'
