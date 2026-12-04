from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, DeleteView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Application
from .forms import RegistrationForm, ApplicationForm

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

class ProfileView(LoginRequiredMixin, ListView):
    model = Application
    template_name = 'design/profile.html'
    context_object_name = 'applications'

    def get_queryset(self):
        queryset = Application.objects.filter(user=self.request.user).order_by('-created_at')
        status = self.request.GET.get('status')
        if status in ['new', 'in_progress', 'completed']:
            queryset = queryset.filter(status=status)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['current_status'] = self.request.GET.get('status', '')
        return context

class ApplicationCreateView(LoginRequiredMixin, CreateView):
    form_class = ApplicationForm
    template_name = 'design/application_form.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

class ApplicationDeleteView(LoginRequiredMixin, DeleteView):
    model = Application
    template_name = 'design/application_confirm_delete.html'
    success_url = reverse_lazy('profile')

    def get_queryset(self):
        return Application.objects.filter(user=self.request.user, status='new')