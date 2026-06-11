from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils import timezone

class UserManager(BaseUserManager):
    def create_user(self, email, name, password=None, role='candidate', **extra_fields):
        if not email:
            raise ValueError('Users must have an email address')
        email = self.normalize_email(email)
        user = self.model(email=email, name=name, role=role, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('role', 'admin')

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, name, password, **extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ('candidate', 'Candidate'),
        ('admin', 'Admin'),
    )
    
    email = models.EmailField(max_length=255, unique=True)
    name = models.CharField(max_length=255)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='candidate')
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)

    objects = UserManager()

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return f"{self.email} ({self.role})"


class Question(models.Model):
    TOPIC_CHOICES = (
        ('Python', 'Python'),
        ('Django', 'Django'),
        ('React', 'React'),
        ('JavaScript', 'JavaScript'),
        ('SQL', 'SQL'),
        ('HTML', 'HTML'),
        ('CSS', 'CSS'),
        ('Data Structures', 'Data Structures'),
        ('Algorithms', 'Algorithms'),
        ('Aptitude', 'Aptitude'),
        ('Reasoning', 'Reasoning'),
        ('English', 'English'),
    )

    DIFFICULTY_CHOICES = (
        ('Easy', 'Easy'),
        ('Medium', 'Medium'),
        ('Hard', 'Hard'),
        ('Extreme Hard', 'Extreme Hard'),
    )

    TYPE_CHOICES = (
        ('coding', 'Coding Challenge'),
        ('text', 'Textual/QA Question'),
        ('multiple_choice', 'Multiple Choice Question'),
    )

    title = models.CharField(max_length=255)
    description = models.TextField()
    topic = models.CharField(max_length=50, choices=TOPIC_CHOICES)
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES)
    question_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='text')
    
    # JSON array of test cases: [{"input": "python", "output": "nohtyp"}, ...]
    test_cases = models.JSONField(default=list, blank=True, help_text="List of test cases for coding tasks")
    
    # Textual answer key or starting stub/reference answer
    answer = models.TextField(blank=True, help_text="Reference solution or expected answer")
    
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"{self.title} - {self.topic} ({self.difficulty})"


class Submission(models.Model):
    STATUS_CHOICES = (
        ('passed', 'Passed'),
        ('failed', 'Failed'),
        ('compile_error', 'Compile Error'),
        ('runtime_error', 'Runtime Error'),
    )

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='submissions')
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='submissions')
    code = models.TextField()
    language = models.CharField(max_length=50, default='python')
    output = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='failed')
    score = models.FloatField(default=0.0)
    execution_time = models.FloatField(default=0.0) # in seconds
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Submission by {self.user.email} for {self.question.title} - {self.status}"


class Recommendation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='recommendations')
    topic = models.CharField(max_length=50)
    recommendation = models.TextField()
    created_at = models.DateTimeField(default=timezone.now)

    def __str__(self):
        return f"Rec for {self.user.email} on {self.topic}"
