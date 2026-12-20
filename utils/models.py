from django.db import models
from policies import Insurer 
from quote import QuoteRequest

class TimeStampModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    isActive = models.BooleanField(default=True)

    class Meta:
        abstract = True

class WebHookEvent(TimeStampModel):
    insurer = models.ForeignKey(Insurer, on_delete=models.PROTECT, related_name='hook')
    
    idempotencyKey = models.CharField(max_length=150)
    eventType = models.CharField(max_length=50)
    processedAt = models.DateTimeField(auto_now=True)
    payload = models.JSONField(blank=True)

    class Meta:
        ordering = ['processedAt']

class NotificationLog(TimeStampModel):
    class ChannelTypes(models.TextChoices):
        WHATSAPP = 'WHATSAPP', 'Whatsapp'
        EMAIL = 'EMAIL', 'Email'
    
    booking = models.ForeignKey(QuoteRequest, on_delete=models.PROTECT, related_name='notification')
    channel = models.CharField(max_length=20, choices=ChannelTypes.choices)
    message = models.CharField(max_length=500)
    sentAt = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['sentAt']
        indexes = models.Index(fields=['booking', 'channel'])