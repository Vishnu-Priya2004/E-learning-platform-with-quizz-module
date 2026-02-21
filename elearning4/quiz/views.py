from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAdminUser

from django.contrib.auth.models import User
from django.db.models import Avg, Count
from django.db.models.functions import TruncDate

from .models import Quiz, Question, Option, Result


# ✅ QUIZ LIST API (THIS WAS MISSING)
@api_view(['GET'])
def quiz_list(request):
    quizzes = Quiz.objects.all()
    data = []

    for quiz in quizzes:
        questions_data = []
        for q in quiz.question_set.all():
            options_data = []
            for opt in q.option_set.all():
                options_data.append({
                    "id": opt.id,
                    "option_text": opt.option_text
                })

            questions_data.append({
                "id": q.id,
                "question_text": q.question_text,
                "options": options_data
            })

        data.append({
            "id": quiz.id,
            "title": quiz.title,
            "description": quiz.description,
            "time_limit": quiz.time_limit,
            "questions": questions_data
        })

    return Response(data)


# ✅ SUBMIT QUIZ
@api_view(['POST'])
def submit_quiz(request):
    answers = request.data.get('answers', [])
    quiz_id = request.data.get('quiz_id')

    user = User.objects.first()  # demo user
    score = 0

    for ans in answers:
        option = Option.objects.get(id=ans)
        if option.is_correct:
            score += 1

    total = len(answers)
    percentage = (score / total) * 100 if total > 0 else 0

    Result.objects.create(
        user=user,
        quiz_id=quiz_id,
        score=score,
        total_questions=total,
        percentage=percentage
    )

    return Response({
        "score": score,
        "percentage": percentage
    })

@api_view(['GET'])
def analytics_dashboard(request):
    results = Result.objects.all()
    data = []

    for r in results:
        data.append({
            "student": r.user.username,
            "quiz": r.quiz.title,
            "score": r.score,
            "total": r.total_questions,
            "percentage": r.percentage,
            "date": str(r.created_at.date())
        })

    return Response(data)