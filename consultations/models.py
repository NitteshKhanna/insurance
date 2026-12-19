from django.db import models
from django.db.models import Q

class TimeStampModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    isActive = models.BooleanField(default=True)

    class Meta:
        abstract = True

class Advisor(TimeStampModel):
    name = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    specialization = models.CharField(max_length=100)
    isAvailable = models.BooleanField(default=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Consultation(TimeStampModel):
    class Status(models.TextChoices):
        Scheduled = 'SCHEDULED', 'SCHEDULED'
        Completed = 'COMPLETED', 'COMPLETED' 
        Cancelled = 'CANCELLED', 'CANCELLED'

    advisor = models.ForeignKey(Advisor, on_delete=models.CASCADE, related_name='consultations')
    
    customerName = models.CharField(max_length=150)
    customerEmail = models.EmailField()
    slotStart = models.DateTimeField()
    slotEnd = models.DateTimeField()
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.Scheduled)
    preExistingConditions = models.JSONField(default=dict,blank=True)

    class Meta:
        ordering = ['created']
        constraints = [
            models.UniqueConstraint(
                fields=['slotStart','advisor'],
                condition=Q(status='SCHEDULED'),
                name="unique_scheduled_advisor_slot"
            )
        ]