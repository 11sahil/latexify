from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from conversions.models import ConversionJob, Template
from conversions.tasks import run_conversion_pipeline
from conversions.utils import build_download_urls
from .serializers import (
    ConversionJobCreateSerializer,
    ConversionJobDetailSerializer,
    TemplateSerializer,
)


class TemplateListView(generics.ListAPIView):
    queryset = Template.objects.all()
    serializer_class = TemplateSerializer
    permission_classes = [permissions.IsAuthenticated]


class ConversionJobListCreateView(generics.ListCreateAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ConversionJob.objects.filter(user=self.request.user).order_by(
            "-created_at"
        )

    def get_serializer_class(self):
        if self.request.method == "POST":
            return ConversionJobCreateSerializer
        return ConversionJobDetailSerializer

    def perform_create(self, serializer):
        job = serializer.save()
        run_conversion_pipeline.delay(str(job.id))


class ConversionJobDetailView(generics.RetrieveAPIView):
    serializer_class = ConversionJobDetailSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return ConversionJob.objects.filter(user=self.request.user)


@api_view(["GET"])
@permission_classes([permissions.IsAuthenticated])
def job_download_view(request, pk):
    job = get_object_or_404(ConversionJob, pk=pk, user=request.user)
    urls = build_download_urls(job)
    return Response(urls)

