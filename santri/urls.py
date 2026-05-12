from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path("home/", TemplateView.as_view(template_name="home.html"), name="home"),
    path("biodata/", TemplateView.as_view(template_name="biodata.html"), name="biodata"),
    path("jadwal/", TemplateView.as_view(template_name="jadwal.html"), name="jadwal"),
    path("galeri/", TemplateView.as_view(template_name="galeri.html"), name="galeri"),
    path("feedback/", TemplateView.as_view(template_name="feedback.html"), name="feedback"),
]