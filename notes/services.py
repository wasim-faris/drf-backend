from django.db.models import Q
from rest_framework.exceptions import NotFound

from .models import Note


def create_note(user, validated_data):
    return Note.objects.create(
        owner=user,
        title=validated_data["title"],
        content=validated_data["content"],
        category=validated_data.get("category", ""),
        is_pinned=validated_data.get("is_pinned", False),
    )


def get_note(user, note_id):
    try:
        note = Note.objects.get(owner=user, id=note_id)
    except Note.DoesNotExist:
        raise NotFound("Note not found")

    return note


def update_note(note, validated_data):

    note.title = validated_data.get("title", note.title)
    note.content = validated_data.get("content", note.content)
    note.category = validated_data.get("category", note.category)
    note.is_pinned = validated_data.get("is_pinned", note.is_pinned)

    note.save()

    return note


def delete_note(note):
    note.delete()


def get_notes(
    user, search=None, category=None, is_pinned=None, ordering="-created_att"
):
    notes = Note.objects.filter(owner=user)

    if search:
        notes = notes.filter(Q(title__icontains=search) | Q(content__icontains=search))

    if category:
        notes = notes.filter(category=category)
    if is_pinned is not None:
        notes = notes.filter(is_pinned=is_pinned)

    notes = notes.order_by(ordering)

    return notes
