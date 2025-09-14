from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Calculation
from .serializers import CalculationSerializer


class CalculationAPIView(APIView):
    """
    API endpoint for performing calculations.
    Supports POST requests to create new calculations and GET requests to retrieve all calculations.
    """
    def post(self, request):
        """
        Performs a calculation based on the data in the request.
        Returns the result of the calculation.
        """
        serializer = CalculationSerializer(data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data, status=status.HTTP_201_CREATED)
            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
            except Exception as e:
                return Response({"error": "An unexpected error occurred."}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def get(self, request):
        """
        Retrieves all calculation records.
        """
        calculations = Calculation.objects.all()
        serializer = CalculationSerializer(calculations, many=True)
        return Response(serializer.data)


class CalculationDetailAPIView(APIView):
    """
    API endpoint for retrieving, updating, and deleting a single calculation record.
    """
    def get_object(self, pk):
        """
        Helper method to retrieve a Calculation object by its primary key.
        Returns None if the object does not exist.
        """
        try:
            return Calculation.objects.get(pk=pk)
        except Calculation.DoesNotExist:
            return None

    def get(self, request, pk):
        """
        Retrieves a specific calculation record by its primary key.
        """
        calculation = self.get_object(pk)
        if calculation:
            serializer = CalculationSerializer(calculation)
            return Response(serializer.data)
        return Response(status=status.HTTP_404_NOT_FOUND)

    def put(self, request, pk):
        """
        Updates an existing calculation record.
        """
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)

        serializer = CalculationSerializer(calculation, data=request.data)
        if serializer.is_valid():
            try:
                serializer.save()
                return Response(serializer.data)
            except ValueError as e:
                return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        """
        Deletes a calculation record.
        """
        calculation = self.get_object(pk)
        if not calculation:
            return Response(status=status.HTTP_404_NOT_FOUND)

        calculation.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)