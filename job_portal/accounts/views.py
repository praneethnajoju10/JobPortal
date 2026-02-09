from django.shortcuts import render, redirect
from .models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from jobs.models import Job, Application

def register(request):
    if request.method == "POST":
        role = request.POST['role']
        user = User.objects.create_user(
            username=request.POST['username'],
            password=request.POST['password']
        )

        if role == "recruiter":
            user.is_recruiter = True
        else:
            user.is_seeker = True

        user.save()
        return redirect('login')

    return render(request, 'accounts/register.html')


def login_user(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST['username'],
            password=request.POST['password']
        )
        if user:
            login(request, user)
            return redirect('job_list')
    return render(request,'accounts/login.html')


def logout_user(request):
    logout(request)
    return redirect('login')


@login_required
def recruiter_dashboard(request):
    jobs = Job.objects.filter(recruiter=request.user)
    return render(request,'jobs/recruiter_dashboard.html',{'jobs':jobs})


@login_required
def seeker_dashboard(request):
    apps = Application.objects.filter(seeker=request.user)
    return render(request,'jobs/seeker_dashboard.html',{'apps':apps})
