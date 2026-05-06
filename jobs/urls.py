from django.urls import path
from .views import *

urlpatterns = [


    path('api/create-job/', create_job),
    path('jobs/', get_jobs),
    path('api/apply/', apply_job),
    path('candidates/<int:job_id>/', get_candidates),
    path('api/notifications/', get_notifications),
    path('api/read/<int:id>/', mark_read),
    path('api/unread/<int:id>/', mark_unread),
]