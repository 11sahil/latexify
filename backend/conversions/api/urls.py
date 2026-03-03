from django.urls import path

from .views import (
    ConversionJobDetailView,
    ConversionJobListCreateView,
    TemplateListView,
    job_download_view,
)

urlpatterns = [
    path("templates/", TemplateListView.as_view(), name="template-list"),
    path("jobs/", ConversionJobListCreateView.as_view(), name="job-list-create"),
    path("jobs/<uuid:pk>/", ConversionJobDetailView.as_view(), name="job-detail"),
    path("jobs/<uuid:pk>/download/", job_download_view, name="job-download"),
]

