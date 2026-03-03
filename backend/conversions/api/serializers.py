from rest_framework import serializers

from conversions.models import ConversionJob, Template


class TemplateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Template
        fields = ["id", "name", "description"]


class ConversionJobCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConversionJob
        fields = [
            "id",
            "docx_file",
            "bib_file",
            "template_choice",
            "special_instructions",
        ]
        read_only_fields = ["id"]

    def create(self, validated_data):
        user = self.context["request"].user
        return ConversionJob.objects.create(user=user, **validated_data)


class ConversionJobDetailSerializer(serializers.ModelSerializer):
    template_choice = TemplateSerializer(read_only=True)

    class Meta:
        model = ConversionJob
        fields = [
            "id",
            "status",
            "created_at",
            "completed_at",
            "template_choice",
            "special_instructions",
            "output_pdf",
            "output_zip",
            "qa_report",
            "last_error",
        ]

