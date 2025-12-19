from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import AllowAny
from .serializers import SOSSerializer, NotificationSerializer
from .models import Notification

class SOSAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SOSSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response({'status': 'success'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NotificationListAPIView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        notifications = Notification.objects.order_by('-timestamp')[:20]
        serializer = NotificationSerializer(notifications, many=True)
        return Response(serializer.data)

class ReportIssueAPIView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        data = request.data
        user = request.user if request.user.is_authenticated else None

        # Save notification
        Notification.objects.create(
            message=f"Issue reported by {data.get('names')}: {data.get('issue')}",
            user=user
        )

        return Response({'status': 'success'}, status=201)




