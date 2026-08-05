from rest_framework import serializers

from .models import Note


class NoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Note
        fields = [
            "id",
            "title",
            "content",
            "category",
            "is_pinned",
            "created_at",
            "updated_at",
        ]
        read_only_fields = [
            "id",
            "created_at",
            "updated_at",
        ]

    def validate_title(self, value):
        value = value.strip()

        if len(value) < 3:
            raise serializers.ValidationError("Title must be at least 3 characters.")

        return value

    def validate_content(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError("Content cannot be empty.")

        return value

    def validate_category(self, value):
        return value.strip()
