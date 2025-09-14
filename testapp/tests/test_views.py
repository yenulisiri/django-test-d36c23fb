from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculation
import json


class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.client.force_authenticate(user=self.user)

    def test_calculation_post_valid(self):
        url = reverse('calculation-list')
        data = {'operation': 'add', 'operand1': 2.5, 'operand2': 3.7}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['operand1'], 2.5)
        self.assertEqual(response.data['operand2'], 3.7)
        self.assertEqual(response.data['result'], 6.2)

        data = {'operation': 'add', 'operand1': -1.5, 'operand2': 4.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['operand1'], -1.5)
        self.assertEqual(response.data['operand2'], 4.0)
        self.assertEqual(response.data['result'], 2.5)


        data = {'operation': 'subtract', 'operand1': 10.5, 'operand2': 5.2}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['operand1'], 10.5)
        self.assertEqual(response.data['operand2'], 5.2)
        self.assertEqual(response.data['result'], 5.3)

        data = {'operation': 'subtract', 'operand1': -5.0, 'operand2': -10.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['operand1'], -5.0)
        self.assertEqual(response.data['operand2'], -10.0)
        self.assertEqual(response.data['result'], 5.0)

        data = {'operation': 'multiply', 'operand1': 2.5, 'operand2': 4.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['operand1'], 2.5)
        self.assertEqual(response.data['operand2'], 4.0)
        self.assertEqual(response.data['result'], 10.0)

        data = {'operation': 'multiply', 'operand1': 2.5, 'operand2': -4.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'multiply')
        self.assertEqual(response.data['operand1'], 2.5)
        self.assertEqual(response.data['operand2'], -4.0)
        self.assertEqual(response.data['result'], -10.0)

        data = {'operation': 'divide', 'operand1': 10.0, 'operand2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['operand1'], 10.0)
        self.assertEqual(response.data['operand2'], 2.0)
        self.assertEqual(response.data['result'], 5.0)

        data = {'operation': 'divide', 'operand1': -10.0, 'operand2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data['operation'], 'divide')
        self.assertEqual(response.data['operand1'], -10.0)
        self.assertEqual(response.data['operand2'], 2.0)
        self.assertEqual(response.data['result'], -5.0)

    def test_calculation_post_invalid(self):
        url = reverse('calculation-list')
        data = {'operation': 'add', 'operand1': 'abc', 'operand2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operand1', response.data)

        data = {'operation': 'add', 'operand1': 3.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operand2', response.data)

        data = {'operation': 'subtract', 'operand1': 'abc', 'operand2': 5.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operand1', response.data)

        data = {'operation': 'multiply', 'operand1': 2.5, 'operand2': 'abc'}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operand2', response.data)

        data = {'operation': 'divide', 'operand1': 10.0, 'operand2': 0.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        self.assertEqual(response.data['error'], 'Division by zero is not allowed.')

        data = {'operation': 'divide', 'operand1': 'abc', 'operand2': 2.0}
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('operand1', response.data)

    def test_calculation_get(self):
        url = reverse('calculation-list')
        Calculation.objects.create(operation='add', operand1=10.0, operand2=5.0, result=15.0)
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['operation'], 'add')
        self.assertEqual(response.data[0]['operand1'], 10.0)
        self.assertEqual(response.data[0]['operand2'], 5.0)
        self.assertEqual(response.data[0]['result'], 15.0)

    def test_calculation_detail_get_valid(self):
        calculation = Calculation.objects.create(operation='add', operand1=10.0, operand2=5.0, result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['operation'], 'add')
        self.assertEqual(response.data['operand1'], 10.0)
        self.assertEqual(response.data['operand2'], 5.0)
        self.assertEqual(response.data['result'], 15.0)

    def test_calculation_detail_get_invalid(self):
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_calculation_detail_put_valid(self):
        calculation = Calculation.objects.create(operation='add', operand1=10.0, operand2=5.0, result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        data = {'operation': 'subtract', 'operand1': 20.0, 'operand2': 10.0}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['operation'], 'subtract')
        self.assertEqual(response.data['operand1'], 20.0)
        self.assertEqual(response.data['operand2'], 10.0)
        self.assertEqual(response.data['result'], 10.0)  # Recalculated

    def test_calculation_detail_put_invalid(self):
        calculation = Calculation.objects.create(operation='add', operand1=10.0, operand2=5.0, result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        data = {'operation': 'divide', 'operand1': 20.0, 'operand2': 0.0}
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

    def test_calculation_detail_delete_valid(self):
        calculation = Calculation.objects.create(operation='add', operand1=10.0, operand2=5.0, result=15.0)
        url = reverse('calculation-detail', args=[calculation.id])
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Calculation.objects.filter(id=calculation.id).exists())

    def test_calculation_detail_delete_invalid(self):
        url = reverse('calculation-detail', args=[999])  # Non-existent ID
        response = self.client.delete(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)