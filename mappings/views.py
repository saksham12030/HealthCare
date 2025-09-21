from rest_framework import status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from .models import PatientDoctorMapping
from .serializers import PatientDoctorMappingSerializer, PatientDoctorMappingCreateSerializer
from patients.models import Patient

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def create_mapping(request):
    serializer = PatientDoctorMappingCreateSerializer(data=request.data)
    if serializer.is_valid():
        # Verify patient belongs to the user
        patient = serializer.validated_data['patient']
        if patient.created_by != request.user:
            return Response({
                'error': 'You can only assign doctors to your own patients'
            }, status=status.HTTP_403_FORBIDDEN)
        
        mapping = serializer.save()
        response_serializer = PatientDoctorMappingSerializer(mapping)
        return Response({
            'message': 'Patient assigned to doctor successfully',
            'mapping': response_serializer.data
        }, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def list_mappings(request):
    # Only show mappings for patients created by the user
    user_patients = Patient.objects.filter(created_by=request.user)
    mappings = PatientDoctorMapping.objects.filter(patient__in=user_patients, is_active=True)
    serializer = PatientDoctorMappingSerializer(mappings, many=True)
    return Response({
        'message': 'Patient-doctor mappings retrieved successfully',
        'mappings': serializer.data
    }, status=status.HTTP_200_OK)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_patient_doctors(request, patient_id):
    try:
        patient = Patient.objects.get(id=patient_id, created_by=request.user)
        mappings = PatientDoctorMapping.objects.filter(patient=patient, is_active=True)
        serializer = PatientDoctorMappingSerializer(mappings, many=True)
        return Response({
            'message': 'Patient doctors retrieved successfully',
            'patient': patient.name,
            'doctors': serializer.data
        }, status=status.HTTP_200_OK)
    except Patient.DoesNotExist:
        return Response({
            'error': 'Patient not found'
        }, status=status.HTTP_404_NOT_FOUND)

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_mapping(request, mapping_id):
    try:
        mapping = PatientDoctorMapping.objects.get(id=mapping_id)
        # Verify patient belongs to the user
        if mapping.patient.created_by != request.user:
            return Response({
                'error': 'You do not have permission to modify this mapping'
            }, status=status.HTTP_403_FORBIDDEN)
        
        mapping.is_active = False
        mapping.save()
        return Response({
            'message': 'Doctor removed from patient successfully'
        }, status=status.HTTP_200_OK)
    except PatientDoctorMapping.DoesNotExist:
        return Response({
            'error': 'Mapping not found'
        }, status=status.HTTP_404_NOT_FOUND)