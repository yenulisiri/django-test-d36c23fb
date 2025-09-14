from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.core.exceptions import ValidationError


class Calculation(models.Model):
    """
    Represents a single calculation performed by the calculator.
    Stores the operation, operands, and the result.
    """
    operation = models.CharField(max_length=10, help_text="The operation performed (add, subtract, multiply, divide)")
    operand1 = models.FloatField(validators=[MinValueValidator(0.0)], help_text="The first operand")
    operand2 = models.FloatField(validators=[MinValueValidator(0.0)], help_text="The second operand")
    result = models.FloatField(help_text="The result of the calculation")
    timestamp = models.DateTimeField(auto_now_add=True, help_text="The timestamp of the calculation")

    def __str__(self):
        return f"{self.operation}: {self.operand1} and {self.operand2} = {self.result}"

    def clean(self):
        """
        Validates the calculation before saving.
        Specifically, checks for division by zero.
        """
        if self.operation == 'divide' and self.operand2 == 0:
            raise ValidationError("Division by zero is not allowed.")

    def save(self, *args, **kwargs):
        """
        Overrides the save method to perform the calculation and store the result.
        """
        if self.operation == 'add':
            self.result = self.operand1 + self.operand2
        elif self.operation == 'subtract':
            self.result = self.operand1 - self.operand2
        elif self.operation == 'multiply':
            self.result = self.operand1 * self.operand2
        elif self.operation == 'divide':
            if self.operand2 == 0:
                raise ValueError("Division by zero is not allowed.")
            self.result = self.operand1 / self.operand2
        else:
            raise ValueError("Invalid operation.")
        super().save(*args, **kwargs)