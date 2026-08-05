from django.urls import path

from .views import NoteAPIView

urlpatterns = [
    path("", NoteAPIView.as_view(), name="note"),
    path("<uuid:note_id>/", NoteAPIView.as_view(), name="note-details"),
]
