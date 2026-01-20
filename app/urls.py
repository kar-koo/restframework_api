from django.urls import path
from app.views import StudentAPI

urlpatterns = [
    path('details/', StudentAPI.as_view()),
]
