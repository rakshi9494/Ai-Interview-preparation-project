from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    RegisterView, ProfileView, QuestionViewSet,
    SubmissionViewSet, RecommendationView,
    MockInterviewView, AnalyticsView
)

router = DefaultRouter()
router.register(r'questions', QuestionViewSet, basename='question')
router.register(r'submissions', SubmissionViewSet, basename='submission')

urlpatterns = [
    # Auth Endpoints
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/profile/', ProfileView.as_view(), name='profile'),
    
    # Core Functionality Router
    path('', include(router.urls)),
    
    # Recommendation, Mock Interviews, Analytics
    path('recommendations/', RecommendationView.as_view(), name='recommendation'),
    path('mock-interviews/', MockInterviewView.as_view(), name='mock-interview'),
    path('analytics/', AnalyticsView.as_view(), name='analytics'),
]
