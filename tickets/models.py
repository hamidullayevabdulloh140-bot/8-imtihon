from django.db import models
from events.models import Event

class Ticket(models.Model):
    TICKET_TYPES = [
        ('VIP', 'VIP'),
        ('STANDARD', 'Standard'),
        ('EARLY_BIRD', 'Early Bird'),
        ('STUDENT', 'Student'),
    ]
    
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='tickets')
    ticket_type = models.CharField(max_length=20, choices=TICKET_TYPES)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    total_quantity = models.PositiveIntegerField()
    available_quantity = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.ticket_type} - {self.event.title}"
    
    def save(self, *args, **kwargs):
        if not self.pk:
            self.available_quantity = self.total_quantity
        super().save(*args, **kwargs)