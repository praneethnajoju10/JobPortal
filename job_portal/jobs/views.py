from django.shortcuts import render
from django.shortcuts import render, redirect
from .models import Job
from django.contrib.auth.decorators import login_required
from .models import Application


@login_required
def add_job(request):
    if request.method == "POST":
        Job.objects.create(
            recruiter=request.user,
            title=request.POST['title'],
            description=request.POST['description'],
            location=request.POST['location'],
            salary=request.POST['salary']
        )
        return redirect('job_list')
    return render(request, 'jobs/add_job.html')


def job_list(request):
    jobs = Job.objects.all()
    return render(request, 'jobs/job_list.html', {'jobs': jobs})



@login_required
def apply_job(request, id):
    job = Job.objects.get(id=id)
    if request.method == "POST":
        Application.objects.create(
            job=job,
            seeker=request.user,
            resume=request.FILES['resume']
        )
        return redirect('job_list')
    return render(request, 'jobs/apply.html', {'job': job})


def job_list(request):
    query = request.GET.get('q')

    if query:
        jobs = Job.objects.filter(title__icontains=query)
    else:
        jobs = Job.objects.all()

    return render(request, 'jobs/job_list.html', {'jobs': jobs})
