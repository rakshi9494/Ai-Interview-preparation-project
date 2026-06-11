from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase
from api.models import Question, Submission, Recommendation

User = get_user_model()

class APITests(APITestCase):
    def setUp(self):
        # Create candidate user
        self.candidate = User.objects.create_user(
            email="candidate@test.com",
            name="Test Candidate",
            password="testpassword123",
            role="candidate"
        )
        # Create admin user
        self.admin = User.objects.create_superuser(
            email="admin@test.com",
            name="Test Admin",
            password="adminpassword123"
        )
        
        # Create a Python coding question
        self.coding_question = Question.objects.create(
            title="Reverse String Test",
            description="Reverse 'python' to 'nohtyp'",
            topic="Python",
            difficulty="Easy",
            question_type="coding",
            test_cases=[{"input": "", "output": "nohtyp"}],
            answer='s = "python"\nprint(s[::-1])'
        )

    def get_jwt_token(self, email, password):
        url = reverse('token_obtain_pair')
        response = self.client.post(url, {"email": email, "password": password})
        return response.data.get('access')

    def test_registration(self):
        url = reverse('register')
        payload = {
            "name": "New User",
            "email": "newuser@test.com",
            "password": "newpassword123",
            "role": "candidate"
        }
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="newuser@test.com").exists())

    def test_profile_retrieval(self):
        token = self.get_jwt_token("candidate@test.com", "testpassword123")
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        url = reverse('profile')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['email'], "candidate@test.com")

    def test_question_crud_permissions(self):
        # Candidate should NOT be able to post questions
        token = self.get_jwt_token("candidate@test.com", "testpassword123")
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        url = reverse('question-list')
        
        payload = {
            "title": "Unauthorized Q",
            "description": "...",
            "topic": "Python",
            "difficulty": "Easy",
            "question_type": "text"
        }
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

        # Admin SHOULD be able to post questions
        admin_token = self.get_jwt_token("admin@test.com", "adminpassword123")
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {admin_token}')
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_coding_submission_and_execution(self):
        token = self.get_jwt_token("candidate@test.com", "testpassword123")
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        url = reverse('submission-list')
        payload = {
            "question": self.coding_question.id,
            "code": 's = "python"\nprint(s[::-1])',
            "language": "python"
        }
        
        response = self.client.post(url, payload)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['status'], 'passed')
        self.assertEqual(response.data['score'], 100.0)

        # Let's test a failed submission
        payload_fail = {
            "question": self.coding_question.id,
            "code": 'print("wrong_output")',
            "language": "python"
        }
        response_fail = self.client.post(url, payload_fail)
        self.assertEqual(response_fail.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response_fail.data['status'], 'failed')

    def test_mock_interview_endpoints(self):
        token = self.get_jwt_token("candidate@test.com", "testpassword123")
        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {token}')
        
        url = reverse('mock-interview')
        
        # Test GET
        response_get = self.client.get(f"{url}?type=Technical")
        self.assertEqual(response_get.status_code, status.HTTP_200_OK)
        self.assertIn('questions', response_get.data)
        
        # Test POST evaluation
        payload = {
            "interview_type": "Technical",
            "answers": [
                {"question": "What is Python?", "answer": "Python is an interpreted, high-level object-oriented programming language."}
            ]
        }
        response_post = self.client.post(url, payload, format='json')
        self.assertEqual(response_post.status_code, status.HTTP_200_OK)
        self.assertIn('score', response_post.data)
        self.assertIn('feedback', response_post.data)
