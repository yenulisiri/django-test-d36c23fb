from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Calculation


class CalculationSerializer(serializers.ModelSerializer):
    """
    Serializer for the Calculation model.
    Handles validation and conversion of Calculation objects to/from JSON.
    """
    class Meta:
        model = Calculation
        fields = ['id', 'operation', 'operand1', 'operand2', 'result', 'timestamp']
        read_only_fields = ['id', 'result', 'timestamp']

    def validate_operation(self, value):
        """
        Custom validation for the 'operation' field.
        Ensures that the operation is one of the allowed values.
        """
        allowed_operations = ['add', 'subtract', 'multiply', 'divide']
        if value not in allowed_operations:
            raise serializers.ValidationError("Invalid operation. Allowed operations are: add, subtract, multiply, divide")
        return value