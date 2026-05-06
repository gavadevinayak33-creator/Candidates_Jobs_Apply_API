from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from .models import Job, Candidate, Application, Notification
from .serializers import JobSerializer, NotificationSerializer



@api_view(['POST'])
def create_job(request):
    serializer = JobSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response({"msg": "Job Created"})



@api_view(['GET'])
def get_jobs(request):
    jobs = Job.objects.all()
    serializer = JobSerializer(jobs, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def apply_job(request):
    name = request.data.get('name')
    email = request.data.get('email')
    skills = request.data.get('skills')
    job_id = request.data.get('job_id')

    job = Job.objects.get(id=job_id)

    candidate = Candidate.objects.create(
        name=name,
        email=email,
        skills=skills
    )

    job_skills = set(job.required_skills.lower().split(","))
    cand_skills = set(skills.lower().split(","))

    match = job_skills.intersection(cand_skills)
    score = (len(match) * 100) // len(job_skills)

  
    Application.objects.create(
        job=job,
        candidate=candidate,
        score=score
    )

    # Create Notification
    Notification.objects.create(
        message=f"{name} applied for {job.title} with score {score}%"
    )

    return Response({"score": score})

@api_view(['GET'])
def get_candidates(request, job_id):
    apps = Application.objects.filter(job_id=job_id).order_by('-score')

    result = []
    for app in apps:
        result.append({
            "candidate_name": app.candidate.name,
            "email": app.candidate.email,
            "skills": app.candidate.skills,
            "job": app.job.title,
            "score": app.score
        })

    return Response(result)


@api_view(['GET'])
def get_notifications(request):
    notes = Notification.objects.all().order_by('-created_at')
    serializer = NotificationSerializer(notes, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def mark_read(request, id):
    note = Notification.objects.get(id=id)
    note.is_read = True
    note.save()
    return Response({"msg": "Marked as read"})

@api_view(['POST'])
def mark_unread(request, id):
    note = Notification.objects.get(id=id)
    note.is_read = False
    note.save()
    return Response({"msg": "Marked as unread"})


