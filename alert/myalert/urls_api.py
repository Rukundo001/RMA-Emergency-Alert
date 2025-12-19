from django.urls import path
from .views_api import SOSAPIView, NotificationListAPIView
from .views_api import ReportIssueAPIView

urlpatterns = [
    path('sos/', SOSAPIView.as_view(), name='sos_api'),
    path('notifications/', NotificationListAPIView.as_view(), name='notifications_api'),
    path('report/', ReportIssueAPIView.as_view(), name='report_issue_api'),
]



