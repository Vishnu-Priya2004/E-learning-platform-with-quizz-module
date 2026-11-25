from django.urls import path
from .views import quiz_list, submit_quiz, analytics_dashboard

urlpatterns = [
    path('quizzes/', quiz_list),
    path('submit/', submit_quiz),
    path('analytics/', analytics_dashboard),
]