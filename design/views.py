from django.views.generic import ListView
from .models import Application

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
