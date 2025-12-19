from django.urls import path
from django.urls import include
from myalert.views import (
    hello,
    login_page,
    signup_page,
    forgot_password_page,
    about_page,
    contact_page,
    admin_dashboard_page,
    cadets_page,
    statistics_page,
    notifications_page,
    locations_page,
    staff_page,
    settings_page,
    sos_page,
    logout_page
    
)
from .views import report_page

urlpatterns = [
    # ... your other paths ...
    path('report/', report_page, name='report_page'),
]

urlpatterns = [
    path('hello/', hello, name='hello'),

    # Public landing page
    path('', about_page, name='about'),

    # Auth
    path('login/', login_page, name='login'),
    path('signup/', signup_page, name='signup'),
    path('forgot-password/', forgot_password_page, name='forgot_password'),

    # Public info
    path('about/', about_page, name='about'),
    path('contact/', contact_page, name='contact'),

    # Protected pages
    path('sos/', sos_page, name='sos_page'),
    path('admin-dashboard/', admin_dashboard_page, name='admin_dashboard'),
    path('cadets/', cadets_page, name='cadets'),
    path('statistics/', statistics_page, name='statistics'),
    path('notifications/', notifications_page, name='notifications'),
    path('locations/', locations_page, name='locations'),
    path('staff/', staff_page, name='staff'),
    path('settings/', settings_page, name='settings'),
    path('logout/', logout_page, name='logout'),
    path('api/', include('myalert.urls_api')),
    path('report/', report_page, name='report_page'),


]







