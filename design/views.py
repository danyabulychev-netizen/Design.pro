from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .models import Application, Category
from .forms import RegistrationForm, ApplicationForm, ApplicationStatusForm, CategoryForm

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

class AdminRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    def test_func(self):
        return self.request.user.is_staff

class AdminApplicationListView(AdminRequiredMixin, ListView):
    model = Application
    template_name = 'design/admin_applications.html'
    context_object_name = 'applications'
    ordering = ['-created_at']

class ApplicationStatusUpdateView(AdminRequiredMixin, UpdateView):
    model = Application
    form_class = ApplicationStatusForm
    template_name = 'design/change_status.html'
    success_url = reverse_lazy('admin_applications')

    def get_queryset(self):
        return Application.objects.filter(status='new')

class CategoryListView(AdminRequiredMixin, ListView):
    model = Category
    template_name = 'design/category_list.html'
    context_object_name = 'categories'

class CategoryCreateView(AdminRequiredMixin, CreateView):
    model = Category
    form_class = CategoryForm
    template_name = 'design/category_form.html'
    success_url = reverse_lazy('category_list')

class CategoryDeleteView(AdminRequiredMixin, DeleteView):
    model = Category
    template_name = 'design/category_confirm_delete.html'
    success_url = reverse_lazy('category_list')
