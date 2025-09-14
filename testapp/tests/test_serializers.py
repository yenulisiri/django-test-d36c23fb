from django.test import TestCase
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation
from testapp.serializers import CalculationSerializer


class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_serializer_valid_data(self):
        data = {
            'operation': 'add',
            'operand1': 10.0,
            'operand2': 5.0,
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())
        calculation = serializer.save()
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.operand1, 10.0)
        self.assertEqual(calculation.operand2, 5.0)
        self.assertEqual(calculation.result, 15.0)

    def test_serializer_invalid_data(self):
        data = {
            'operation': 'invalid',
            'operand1': 10.0,
            'operand2': 5.0,
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operation', serializer.errors)

        data = {
            'operation': 'add',
            'operand1': -1.0,
            'operand2': 5.0,
        }
        serializer = CalculationSerializer(data=data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('operand1', serializer.errors)

    def test_serializer_division_by_zero(self):
        data = {
            'operation': 'divide',
            'operand1': 10.0,
            'operand2': 0.0,
        }
        serializer = CalculationSerializer(data=data)
        self.assertTrue(serializer.is_valid())  # Serializer validation passes, but model validation will fail
        with self.assertRaises(ValueError) as context:
            serializer.save()
        self.assertEqual(str(context.exception), 'Division by zero is not allowed.')