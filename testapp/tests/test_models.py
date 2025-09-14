from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculation


class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_model_creation(self):
        calculation = Calculation.objects.create(
            operation='add',
            operand1=10.0,
            operand2=5.0,
            result=15.0  # Initial result, will be recalculated on save
        )
        self.assertIsInstance(calculation, Calculation)
        self.assertEqual(calculation.operation, 'add')
        self.assertEqual(calculation.operand1, 10.0)
        self.assertEqual(calculation.operand2, 5.0)
        self.assertEqual(calculation.result, 15.0)  # Check if recalculated on save

    def test_model_validation(self):
        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                operation='divide',
                operand1=10.0,
                operand2=0.0,
                result=0.0
            )

        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                operation='add',
                operand1=-1.0,
                operand2=5.0,
                result=4.0
            )

        with self.assertRaises(ValidationError):
            Calculation.objects.create(
                operation='add',
                operand1=1.0,
                operand2=-5.0,
                result=-4.0
            )

    def test_model_methods(self):
        calculation = Calculation.objects.create(
            operation='add',
            operand1=10.0,
            operand2=5.0,
            result=0.0  # Initial value, should be overwritten
        )
        self.assertEqual(calculation.result, 15.0)

        calculation = Calculation.objects.create(
            operation='subtract',
            operand1=10.0,
            operand2=5.0,
            result=0.0  # Initial value, should be overwritten
        )
        self.assertEqual(calculation.result, 5.0)

        calculation = Calculation.objects.create(
            operation='multiply',
            operand1=10.0,
            operand2=5.0,
            result=0.0  # Initial value, should be overwritten
        )
        self.assertEqual(calculation.result, 50.0)

        calculation = Calculation.objects.create(
            operation='divide',
            operand1=10.0,
            operand2=5.0,
            result=0.0  # Initial value, should be overwritten
        )
        self.assertEqual(calculation.result, 2.0)

        with self.assertRaises(ValueError):
            Calculation.objects.create(
                operation='invalid',
                operand1=10.0,
                operand2=5.0,
                result=0.0
            )

    def test_clean_method(self):
        calculation = Calculation(operation='divide', operand1=10.0, operand2=0.0, result=0.0)
        with self.assertRaises(ValidationError) as context:
            calculation.clean()
        self.assertEqual(str(context.exception), "['Division by zero is not allowed.']")