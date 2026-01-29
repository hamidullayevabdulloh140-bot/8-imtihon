from rest_framework import serializers
from .models import Event, Category

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name', 'created_at']

class EventSerializer(serializers.ModelSerializer):
    owner = serializers.StringRelatedField(read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Event
        fields = [
            'id', 'title', 'description', 'date', 'location',
            'category', 'category_name', 'owner', 'created_at', 'updated_at'
        ]
        read_only_fields = ['owner', 'created_at', 'updated_at']
    
    def create(self, validated_data):
        # Owner ni request.user dan olamiz
        user = self.context['request'].user
        if not user.is_verified:
            raise serializers.ValidationError("User must be verified to create events")
        
        validated_data['owner'] = user
        return super().create(validated_data)