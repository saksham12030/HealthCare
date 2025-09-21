from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Patient
from .serializers import PatientSerializer, PatientListSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_patient(request):
    serializer = PatientSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        patient = serializer.save()
        return Response({
            'message': 'Patient created successfully',
            'patient': PatientSerializer(patient).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_patients(request):
    patients = Patient.objects.filter(created_by=request.user)
    serializer = PatientListSerializer(patients, many=True)
    return Response({
        'message': 'Patients retrieved successfully',
        'patients': serializer.data
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient(request, patient_id):
    try:
        patient = Patient.objects.get(id=patient_id, created_by=request.user)
        serializer = PatientSerializer(patient)
        return Response({
            'message': 'Patient retrieved successfully',
            'patient': serializer.data
        }, status=status.HTTP_200_OK)
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_patient(request, patient_id):
    try:
        patient = Patient.objects.get(id=patient_id, created_by=request.user)
        serializer = PatientSerializer(patient, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            updated_patient = serializer.save()
            return Response({
                'message': 'Patient updated successfully',
                'patient': PatientSerializer(updated_patient).data
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_patient(request, patient_id):
    try:
        patient = Patient.objects.get(id=patient_id, created_by=request.user)
        patient.delete()
        return Response({
            'message': 'Patient deleted successfully'
        }, status=status.HTTP_200_OK)
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)