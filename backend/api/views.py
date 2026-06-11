import random
from datetime import datetime, timedelta
from django.db.models import Count, Avg, Q
from django.utils import timezone
from rest_framework import viewsets, permissions, status, generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView

from .models import Question, Submission, Recommendation
from .serializers import (
    UserSerializer, RegisterSerializer, QuestionSerializer,
    SubmissionSerializer, RecommendationSerializer
)
from .runner import run_code
from .ai_service import generate_recommendations, evaluate_mock_interview
from django.contrib.auth import get_user_model

User = get_user_model()

# Custom Permissions
class IsAdminUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'admin'

class IsCandidateUser(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == 'candidate'

class AdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return request.user and request.user.is_authenticated
        return request.user and request.user.is_authenticated and request.user.role == 'admin'


# Auth Views
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = (permissions.AllowAny,)
    serializer_class = RegisterSerializer


class ProfileView(APIView):
    permission_classes = (permissions.IsAuthenticated,)

    def get(self, request):
        serializer = UserSerializer(request.user)
        return Response(serializer.data)

    def put(self, request):
        user = request.user
        data = request.data
        user.name = data.get('name', user.name)
        if 'password' in data and len(data['password']) >= 6:
            user.set_password(data['password'])
        user.save()
        serializer = UserSerializer(user)
        return Response(serializer.data)


# Questions ViewSet (CRUD)
class QuestionViewSet(viewsets.ModelViewSet):
    queryset = Question.objects.all().order_by('-created_at')
    serializer_class = QuestionSerializer
    permission_classes = [AdminOrReadOnly]

    def get_queryset(self):
        queryset = Question.objects.all().order_by('-created_at')
        topic = self.request.query_params.get('topic', None)
        difficulty = self.request.query_params.get('difficulty', None)
        q_type = self.request.query_params.get('type', None)

        if topic:
            queryset = queryset.filter(topic=topic)
        if difficulty:
            queryset = queryset.filter(difficulty=difficulty)
        if q_type:
            queryset = queryset.filter(question_type=q_type)
        return queryset


# Submissions ViewSet
class SubmissionViewSet(viewsets.ModelViewSet):
    serializer_class = SubmissionSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'admin':
            return Submission.objects.all().order_by('-created_at')
        return Submission.objects.filter(user=user).order_by('-created_at')

    def create(self, request, *args, **kwargs):
        # Candidates or Admins can submit code to be tested
        question_id = request.data.get('question')
        code = request.data.get('code')
        language = request.data.get('language', 'python')
        
        try:
            question = Question.objects.get(id=question_id)
        except Question.DoesNotExist:
            return Response({"error": "Question not found"}, status=status.HTTP_404_NOT_FOUND)

        # Run code against test cases
        test_cases = question.test_cases if question.test_cases else []
        
        # If textual question, we perform text grading rather than execution
        if question.question_type != 'coding':
            if question.question_type == 'multiple_choice':
                is_correct = code.strip().lower() == question.answer.strip().lower()
                run_result = {
                    "status": "passed" if is_correct else "failed",
                    "output": "Correct! Selected option matches the answer." if is_correct else f"Incorrect choice. You selected: '{code}'.",
                    "error_message": "",
                    "score": 100.0 if is_correct else 0.0,
                    "execution_time": 0.0
                }
            else:
                # Basic text similarity / logic validation
                # For simplicity, text questions score 100% on submission
                run_result = {
                    "status": "passed",
                    "output": "Text answer submitted.",
                    "error_message": "",
                    "score": 100.0,
                    "execution_time": 0.0
                }
        else:
            run_result = run_code(code, language, test_cases)

        # Save submission
        submission = Submission.objects.create(
            user=request.user,
            question=question,
            code=code,
            language=language,
            output=run_result["output"],
            status=run_result["status"],
            score=run_result["score"],
            execution_time=run_result["execution_time"]
        )

        serializer = self.get_serializer(submission)
        return Response(serializer.data, status=status.HTTP_201_CREATED)


# AI Recommendation View
class RecommendationView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user
        recs = Recommendation.objects.filter(user=user).order_by('-created_at')
        
        # If no recommendation exists yet, trigger recommendation generation
        if not recs.exists():
            return self.post(request)
            
        serializer = RecommendationSerializer(recs.first())
        return Response(serializer.data)

    def post(self, request):
        user = request.user
        submissions = Submission.objects.filter(user=user)
        
        # Run generator
        rec_data = generate_recommendations(user, list(submissions))
        
        # Store in db for history
        rec_obj = Recommendation.objects.create(
            user=user,
            topic=rec_data.get("suggested_topics", ["General"])[0],
            recommendation=json_to_markdown_rec(rec_data)
        )
        
        return Response({
            "id": rec_obj.id,
            "user": user.id,
            "topic": rec_obj.topic,
            "recommendation": rec_obj.recommendation,
            "created_at": rec_obj.created_at,
            "structured_data": rec_data
        })

def json_to_markdown_rec(data):
    """Formats AI recommendations dict into a clean Markdown string."""
    md = f"### Performance Summary\n{data.get('summary', '')}\n\n"
    md += "### Weak Topics Identified\n"
    if data.get('weaknesses'):
        for w in data['weaknesses']:
            md += f"- **{w}**\n"
    else:
        md += "- None! Keep up the good work.\n"
    
    md += "\n### Recommended Study Plan\n"
    for step in data.get('study_plan', []):
        md += f"- {step}\n"
    return md


# Mock Interview View
class MockInterviewView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        # Start a new mock interview: generate random questions matching MNC rounds
        category = request.query_params.get('type', 'OnlineAssessment') # OnlineAssessment | TechnicalCoding | HRBehavioral
        
        selected_qs = []
        duration = 15

        if category == 'OnlineAssessment':
            duration = 25
            # 20 random MCQs
            mcqs = list(Question.objects.filter(question_type='multiple_choice'))
            selected_qs = random.sample(mcqs, min(len(mcqs), 20)) if mcqs else []
        elif category == 'TechnicalCoding':
            duration = 30
            # 3 random Coding (Medium, Hard, or Extreme Hard only)
            codings = list(Question.objects.filter(question_type='coding').exclude(difficulty='Easy'))
            selected_qs = random.sample(codings, min(len(codings), 3)) if codings else []
        else: # HRBehavioral
            duration = 15
            selected_qs = [
                {
                    "id": 9991,
                    "title": "Self Introduction",
                    "description": "Tell me about yourself, your background, and why you are interested in this position.",
                    "topic": "HR",
                    "difficulty": "Easy",
                    "question_type": "text",
                    "test_cases": [],
                    "answer": "Describe your background, skills, and projects."
                },
                {
                    "id": 9992,
                    "title": "Technical Project Conflict",
                    "description": "Describe a complex project you worked on. What were the challenges, and how did you resolve them?",
                    "topic": "HR",
                    "difficulty": "Medium",
                    "question_type": "text",
                    "test_cases": [],
                    "answer": "Detail your project, key technical issues, and how you solved them."
                },
                {
                    "id": 9993,
                    "title": "Conflict Resolution",
                    "description": "Tell me about a time you had a conflict or disagreement with a teammate or manager. How did you handle it?",
                    "topic": "HR",
                    "difficulty": "Medium",
                    "question_type": "text",
                    "test_cases": [],
                    "answer": "Detail the situation, your actions, and the positive resolution."
                }
            ]
            return Response({
                "interview_type": category,
                "duration_minutes": duration,
                "questions": selected_qs
            })

        serializer = QuestionSerializer(selected_qs, many=True)
        return Response({
            "interview_type": category,
            "duration_minutes": duration,
            "questions": serializer.data
        })

    def post(self, request):
        # Candidate submits mock interview responses
        interview_type = request.data.get('interview_type', 'OnlineAssessment')
        q_and_a = request.data.get('answers', []) # [{"question": "...", "answer": "..."}]

        if not q_and_a:
            return Response({"error": "No answers provided"}, status=status.HTTP_400_BAD_REQUEST)

        evaluation = evaluate_mock_interview(interview_type, q_and_a)
        return Response(evaluation)


# Dashboard Analytics View
class AnalyticsView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        user = request.user

        if user.role == 'admin':
            return self.get_admin_analytics()
        else:
            return self.get_candidate_analytics(user)

    def get_candidate_analytics(self, user):
        # Aggregate Candidate stats
        subs = Submission.objects.filter(user=user)
        total_attempts = subs.count()
        passed_subs = subs.filter(status='passed')
        solved_count = passed_subs.values('question').distinct().count()
        
        accuracy = (passed_subs.count() / total_attempts * 100) if total_attempts > 0 else 0
        
        # Topic-wise performance
        topic_perf = []
        topics = [choice[0] for choice in Question.TOPIC_CHOICES]
        for t in topics:
            total_t = Question.objects.filter(topic=t).count()
            solved_t = passed_subs.filter(question__topic=t).values('question').distinct().count()
            percentage = (solved_t / total_t * 100) if total_t > 0 else 0
            topic_perf.append({
                "topic": t,
                "total_questions": total_t,
                "solved_questions": solved_t,
                "percentage": round(percentage, 1)
            })

        # Coding Scores average
        avg_score = subs.aggregate(Avg('score'))['score__avg'] or 0.0

        # Submissions by day (last 7 days)
        daily_activity = []
        today = timezone.now().date()
        for i in range(6, -1, -1):
            day = today - timedelta(days=i)
            cnt = subs.filter(created_at__date=day).count()
            daily_activity.append({
                "date": day.strftime('%b %d'),
                "count": cnt
            })

        # Difficulty breakdown
        diffs = ['Easy', 'Medium', 'Hard', 'Extreme Hard']
        diff_analysis = []
        for d in diffs:
            solved_d = passed_subs.filter(question__difficulty=d).values('question').distinct().count()
            total_d = Question.objects.filter(difficulty=d).count()
            diff_analysis.append({
                "difficulty": d,
                "solved": solved_d,
                "total": total_d
            })

        # Strengths & Weaknesses
        weak_topics = []
        strong_topics = []
        for tp in topic_perf:
            if tp["solved_questions"] > 0:
                if tp["percentage"] < 50.0:
                    weak_topics.append(tp["topic"])
                elif tp["percentage"] >= 75.0:
                    strong_topics.append(tp["topic"])

        # Latest recommendation
        latest_rec = Recommendation.objects.filter(user=user).order_by('-created_at').first()
        recommendation_text = latest_rec.recommendation if latest_rec else "Practice more questions to receive personalized AI recommendations."

        # Streak calculation algorithm
        submission_dates = passed_subs.values_list('created_at__date', flat=True).distinct().order_by('-created_at__date')
        streak = 0
        if submission_dates:
            today = timezone.now().date()
            current_date = today
            if submission_dates[0] == today:
                streak = 1
                idx = 1
            elif submission_dates[0] == today - timedelta(days=1):
                streak = 1
                current_date = today - timedelta(days=1)
                idx = 1
            else:
                streak = 0
                idx = 0
            
            if streak > 0:
                for date in submission_dates[idx:]:
                    expected_date = current_date - timedelta(days=streak)
                    if date == expected_date:
                        streak += 1
                    else:
                        break

        return Response({
            "candidate_stats": {
                "solved_count": solved_count,
                "total_attempts": total_attempts,
                "accuracy": round(accuracy, 1),
                "coding_score": round(avg_score, 1),
                "streak": streak,
                "topic_performance": topic_perf,
                "daily_activity": daily_activity,
                "difficulty_analysis": diff_analysis,
                "strengths": strong_topics[:3] or ["N/A"],
                "weaknesses": weak_topics[:3] or ["N/A"],
                "recommendation": recommendation_text
            }
        })

    def get_admin_analytics(self):
        # Aggregate Admin stats
        total_users = User.objects.filter(role='candidate').count()
        
        # Active users in last 30 days (made a submission)
        thirty_days_ago = timezone.now() - timedelta(days=30)
        active_users = User.objects.filter(
            submissions__created_at__gte=thirty_days_ago
        ).distinct().count()

        # Most solved topics
        most_solved_topics = Submission.objects.filter(
            status='passed'
        ).values(
            'question__topic'
        ).annotate(
            count=Count('id')
        ).order_by('-count')[:5]

        solved_topics_data = [
            {"topic": entry['question__topic'], "solved_count": entry['count']}
            for entry in most_solved_topics if entry['question__topic']
        ]

        # User performance reports
        users_report = []
        candidates = User.objects.filter(role='candidate')[:20] # limit to 20
        for c in candidates:
            c_subs = Submission.objects.filter(user=c)
            total = c_subs.count()
            passed = c_subs.filter(status='passed').count()
            acc = (passed / total * 100) if total > 0 else 0.0
            users_report.append({
                "id": c.id,
                "name": c.name,
                "email": c.email,
                "total_submissions": total,
                "accuracy": round(acc, 1),
                "created_at": c.created_at.strftime('%Y-%m-%d')
            })

        return Response({
            "admin_stats": {
                "total_users": total_users,
                "active_users": active_users,
                "most_solved_topics": solved_topics_data,
                "users_report": users_report
            }
        })
