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
@api_view(['POST'])
def submit_quiz(request):
    answers = request.data.get('answers', [])
    quiz_id = request.data.get('quiz_id')

    if not quiz_id:
        return Response(
            {"error": "quiz_id is required"},
            status=400
        )

    try:
        quiz = Quiz.objects.get(id=quiz_id)
    except Quiz.DoesNotExist:
        return Response(
            {"error": "Quiz not found"},
            status=404
        )

    if not isinstance(answers, list):
        return Response(
            {"error": "Answers must be a list"},
            status=400
        )

    score = 0

    for ans in answers:
        try:
            option = Option.objects.get(
                id=ans,
                question__quiz=quiz
            )
        except Option.DoesNotExist:
            return Response(
                {"error": f"Invalid option ID: {ans}"},
                status=400
            )

        if option.is_correct:
            score += 1

    total = quiz.question_set.count()

    percentage = (
        (score / total) * 100 if total > 0 else 0
    )

    user = User.objects.first()

    if user is None:
        return Response(
            {"error": "No user exists in the database"},
            status=400
        )

    Result.objects.create(
        user=user,
        quiz=quiz,
        score=score,
        total_questions=total,
        percentage=percentage
    )

    return Response({
        "quiz": quiz.title,
        "score": score,
        "total_questions": total,
        "percentage": round(percentage, 2)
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
from django.shortcuts import render

def home(request):
    return render(request, 'quiz/home.html')