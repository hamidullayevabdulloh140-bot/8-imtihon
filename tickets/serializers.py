from rest_framework import serializers
from .models import Ticket
from events.models import Event

class TicketSerializer(serializers.ModelSerializer):
    event_title = serializers.CharField(source='event.title', read_only=True)
    event_owner = serializers.CharField(source='event.owner.email', read_only=True)
    
    class Meta:
        model = Ticket
        fields = ['id', 'event', 'event_title', 'event_owner', 
                 'ticket_type', 'price', 'total_quantity', 
                 'available_quantity', 'created_at']
        read_only_fields = ['available_quantity', 'created_at']
    
    def validate(self, data):
        request = self.context.get('request')
        event = data.get('event')
        
        if request and event.owner != request.user:
            raise serializers.ValidationError("Only event owner can create tickets")
        
        return data