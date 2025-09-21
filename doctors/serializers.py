from rest_framework import serializers
from .models import Doctor

class DoctorSerializer(serializers.ModelSerializer):
    created_by = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Doctor
        fields = '__all__'
        read_only_fields = ('id', 'created_by', 'created_at', 'updated_at')
    
    def validate_license_number(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("License number must be at least 5 characters")
        return value
    
    def validate_years_of_experience(self, value):
        if value < 0 or value > 50:
            raise serializers.ValidationError("Years of experience must be between 0 and 50")
        return value
    
    def create(self, validated_data):
        validated_data['created_by'] = self.context['request'].user
        return super().create(validated_data)

class DoctorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = ('id', 'name', 'email', 'phone', 'specialization', 'years_of_experience')