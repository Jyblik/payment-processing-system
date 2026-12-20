from rest_framework.viewsets import ViewSet
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from drf_spectacular.utils import extend_schema

from .mongo import notification_collection
from .serializers import NotificationSerializer
from .repositories import (serialize_notification, get_user_notification)

class NotificationAPI(ViewSet):
    serializer_class=NotificationSerializer
    permission_classes=[IsAuthenticated]

    @extend_schema(responses=NotificationSerializer(many=True))
    def list(self, request):
        user_id = str(self.request.user.id)
        notifications = notification_collection.find({"user_id":user_id})

        data = [
            serialize_notification(notification)
            for notification in notifications
        ]

        serializer = NotificationSerializer(data, many=True)

        return Response(serializer.data)
    @extend_schema(responses=NotificationSerializer(many=True))
    def retrieve(self, request, pk=None):
        user_id = str(self.request.user.id)

        notification = get_user_notification(user_id, pk)

        if notification is None:
            return Response(
                {"detail": "Notification not found"},
                status=status.HTTP_404_NOT_FOUND,
            )

        notification = serialize_notification(notification)

        return Response(NotificationSerializer(notification).data,)