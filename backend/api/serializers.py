from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Question, Submission, Recommendation

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ('id', 'name', 'email', 'role', 'created_at')


class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ('id', 'name', 'email', 'password', 'role')

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            name=validated_data['name'],
            password=validated_data['password'],
            role=validated_data.get('role', 'candidate')
        )
        return user


class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'


class SubmissionQuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ('id', 'title', 'topic', 'difficulty', 'question_type')


class SubmissionSerializer(serializers.ModelSerializer):
    question_details = SubmissionQuestionSerializer(source='question', read_only=True)
    user_email = serializers.EmailField(source='user.email', read_only=True)

    class Meta:
        model = Submission
        fields = ('id', 'user', 'user_email', 'question', 'question_details', 'code', 'language', 'output', 'status', 'score', 'execution_time', 'created_at')
        read_only_fields = ('user', 'status', 'score', 'execution_time', 'output')


class RecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Recommendation
        fields = '__all__'
