from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.core.mail import send_mail
from .models import Profile, Staff, Cadet
from django.contrib.auth import logout



def hello(request): 
    return HttpResponse("Hello, Django!")

# Public pages
def about_page(request):
    return render(request, 'myalert/about.html')

def contact_page(request):
    return render(request, 'myalert/contacts.html')


def signup_page(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        other_name = request.POST.get('other_name')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        faculty = request.POST.get('faculty')
        sex = request.POST.get('sex')
        password = request.POST.get('password')
        confirm = request.POST.get('confirm')

        if password != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('signup')

        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered")
            return redirect('signup')

        user = User.objects.create_user(
            username=email, email=email, password=password,
            first_name=first_name, last_name=other_name
        )
        Profile.objects.create(user=user, phone=phone, role='USER')
        messages.success(request, "Account created successfully")
        return redirect('login')

    return render(request, 'myalert/signup.html')

def forgot_password_page(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        try:
            user = User.objects.get(email=email)
            send_mail(
                subject='RMA Password Reset',
                message='Click the link to reset your password: https://rma.example.com/reset-password/',
                from_email='rmagako@gmail.com',
                recipient_list=[email],
                fail_silently=True
            )
            messages.success(request, 'Reset link sent to your email')
        except User.DoesNotExist:
            messages.error(request, 'Email not found')
    return render(request, 'myalert/forgot_password.html')

# Protected pages
@login_required
def sos_page(request):
    return render(request, 'myalert/sos.html')

@login_required
def admin_dashboard_page(request):
    return render(request, 'myalert/admin_dashboard.html')

@login_required
def cadets_page(request):
    if request.method == "POST":
        Cadet.objects.all().delete()
        names = request.POST.getlist("name")
        intakes = request.POST.getlist("intake")
        locations = request.POST.getlist("location")
        issues = request.POST.getlist("issue")
        for n, i, l, s in zip(names, intakes, locations, issues):
            if n.strip() != "":
                Cadet.objects.create(name=n, intake=i, location=l, issue=s)
        return redirect("cadets")
    cadets = Cadet.objects.all()
    return render(request, "myalert/cadets.html", {"cadets": cadets})

@login_required
def staff_page(request):
    if request.method == "POST":
        Staff.objects.all().delete()
        names = request.POST.getlist("name")
        roles = request.POST.getlist("role")
        phones = request.POST.getlist("phone")
        for n, r, p in zip(names, roles, phones):
            if n.strip() != "":
                Staff.objects.create(name=n, role=r, phone=p)
        return redirect("staff")
    staff_list = Staff.objects.all()
    return render(request, "myalert/other_staff.html", {"staff_list": staff_list})

@login_required
def statistics_page(request):
    return render(request, 'myalert/statistics.html')

@login_required
def notifications_page(request):
    return render(request, 'myalert/notifications.html')

@login_required
def locations_page(request):
    return render(request, 'myalert/locations.html')

@login_required
def settings_page(request):
    return render(request, 'myalert/settings.html')


#login final
def login_page(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)

            # ✅ Redirect admin to admin dashboard
            if user.is_superuser or user.is_staff:
                return redirect('admin_dashboard')

            # ✅ Redirect normal user to SOS page
            return redirect('sos_page')

        else:
            messages.error(request, 'Invalid credentials')

    return render(request, 'myalert/login.html')



def logout_page(request):
    logout(request)
    return redirect('login')



@login_required
def report_page(request):
    return render(request, 'myalert/report.html')
