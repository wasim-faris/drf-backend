from django.db import transaction
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .pagination import NotePagination
from .serializers import NoteSerializer
from .services import create_note, delete_note, get_note, get_notes, update_note


class NoteAPIView(APIView):

    permission_classes = [IsAuthenticated]

    @transaction.atomic
    def post(self, request):
        serializer = NoteSerializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        note = create_note(user=request.user, validated_data=serializer.validated_data)

        return Response(
            {"message": "note created successfully", "data": NoteSerializer(note).data},
            status=status.HTTP_201_CREATED,
        )

    def get(self, request, note_id=None):

        if note_id:

            note = get_note(user=request.user, note_id=note_id)

            return Response(
                {
                    "message": "Note fetched successfully",
                    "data": NoteSerializer(note).data,
                }
            )

        search = request.query_params.get("search")
        category = request.query_params.get("category")
        ordering = request.query_params.get("ordering", "-created_at")

        is_pinned = request.query_params.get("is_pinned")

        if is_pinned is not None:
            is_pinned = is_pinned.lower() == "true"

        notes = get_notes(
            user=request.user,
            search=search,
            category=category,
            is_pinned=is_pinned,
            ordering=ordering,
        )

        paginator = NotePagination()

        paginated_notes = paginator.paginate_queryset(notes, request)

        serializer = NoteSerializer(paginated_notes, many=True)

        return paginator.get_paginated_response(
            {"message": "Notes fetched successfully", "data": serializer.data}
        )

    @transaction.atomic
    def patch(self, request, note_id):
        note = get_note(
            user=request.user,
            note_id=note_id,
        )

        serializer = NoteSerializer(note, data=request.data, partial=True)

        serializer.is_valid(raise_exception=True)

        updated_note = update_note(note=note, validated_data=serializer.validated_data)

        return Response(
            {
                "message": "Note updated successfully",
                "data": NoteSerializer(updated_note).data,
            },
            status=status.HTTP_200_OK,
        )

    @transaction.atomic
    def delete(self, request, note_id):
        note = get_note(user=request.user, note_id=note_id)

        delete_note(note=note)

        return Response(
            {"message": "Note deleted successfully"}, status=status.HTTP_200_OK
        )
