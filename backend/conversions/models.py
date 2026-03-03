import uuid

from django.conf import settings
from django.db import models


class Template(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    cls_file = models.FileField(upload_to="templates/cls/")

    def __str__(self) -> str:
        return self.name


class ConversionJob(models.Model):
    STATUS_PENDING = "PENDING"
    STATUS_PROCESSING = "PROCESSING"
    STATUS_QA = "QA"
    STATUS_READY = "READY"
    STATUS_FAILED = "FAILED"

    STATUS_CHOICES = [
        (STATUS_PENDING, "Pending"),
        (STATUS_PROCESSING, "Processing"),
        (STATUS_QA, "QA"),
        (STATUS_READY, "Ready"),
        (STATUS_FAILED, "Failed"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="jobs"
    )
    docx_file = models.FileField(upload_to="jobs/docx/")
    bib_file = models.FileField(upload_to="jobs/bib/", blank=True, null=True)

    template_choice = models.ForeignKey(
        Template, on_delete=models.PROTECT, related_name="jobs"
    )
    special_instructions = models.CharField(max_length=300, blank=True)

    status = models.CharField(
        max_length=16, choices=STATUS_CHOICES, default=STATUS_PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True, null=True)

    output_zip = models.FileField(upload_to="jobs/output/", blank=True, null=True)
    output_pdf = models.FileField(upload_to="jobs/output/", blank=True, null=True)
    qa_report = models.TextField(blank=True)

    last_error = models.TextField(blank=True)

    def __str__(self) -> str:
        return f"{self.id} ({self.user})"

