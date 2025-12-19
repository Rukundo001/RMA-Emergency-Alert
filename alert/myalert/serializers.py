from rest_framework import serializers
from .models import Notification, Location

class SOSSerializer(serializers.Serializer):
    description = serializers.CharField()
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()

    def create(self, validated_data):
        user = self.context['request'].user if self.context['request'].user.is_authenticated else None

        Notification.objects.create(
            message=validated_data['description'],
            user=user
        )

        Location.objects.create(
            latitude=validated_data['latitude'],
            longitude=validated_data['longitude'],
            user=user
        )

        return validated_data


class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['message', 'timestamp', 'user']
