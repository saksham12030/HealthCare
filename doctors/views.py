from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import Doctor
from .serializers import DoctorSerializer, DoctorListSerializer

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_doctor(request):
    serializer = DoctorSerializer(data=request.data, context={'request': request})
    if serializer.is_valid():
        doctor = serializer.save()
        return Response({
            'message': 'Doctor created successfully',
            'doctor': DoctorSerializer(doctor).data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_doctors(request):
    doctors = Doctor.objects.all()
    serializer = DoctorListSerializer(doctors, many=True)
    return Response({
        'message': 'Doctors retrieved successfully',
        'doctors': serializer.data
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_doctor(request, doctor_id):
    try:
        doctor = Doctor.objects.get(id=doctor_id)
        serializer = DoctorSerializer(doctor)
        return Response({
            'message': 'Doctor retrieved successfully',
            'doctor': serializer.data
        }, status=status.HTTP_200_OK)
    except Doctor.DoesNotExist:
        return Response({
            'error': 'Doctor not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['PUT'])
@permission_classes([IsAuthenticated])
def update_doctor(request, doctor_id):
    try:
        doctor = Doctor.objects.get(id=doctor_id)
        # Only allow the creator to update
        if doctor.created_by != request.user:
            return Response({
                'error': 'You do not have permission to update this doctor'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = DoctorSerializer(doctor, data=request.data, partial=True, context={'request': request})
        if serializer.is_valid():
            updated_doctor = serializer.save()
            return Response({
                'message': 'Doctor updated successfully',
                'doctor': DoctorSerializer(updated_doctor).data
            }, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    except Doctor.DoesNotExist:
        return Response({
            'error': 'Doctor not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_doctor(request, doctor_id):
    try:
        doctor = Doctor.objects.get(id=doctor_id)
        # Only allow the creator to delete
        if doctor.created_by != request.user:
            return Response({
                'error': 'You do not have permission to delete this doctor'
            }, status=status.HTTP_403_FORBIDDEN)
        
        doctor.delete()
        return Response({
            'message': 'Doctor deleted successfully'
        }, status=status.HTTP_200_OK)
    except Doctor.DoesNotExist:
        return Response({
            'error': 'Doctor not found'
        }, status=status.HTTP_404_NOT_FOUND)