from django.db import models
import uuid

class TimeStampModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    isActive = models.BooleanField(default=True)

    class Meta:
        abstract = True

class QuoteRequest(TimeStampModel):
    class Status(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PROCESSING = 'PROCESSING', 'Processing'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED', 'Failed'

    uuid = models.CharField(max_length=50, default=str(uuid.uuid4()))
    customerEmail = models.EmailField()
    age = models.SmallIntegerField()
    coverageAmount = models.BigIntegerField()
    preExistingConditions = models.JSONField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices)
    resultPayload = models.JSONField(blank=True)

    class Meta:
        ordering = ['created']
        indexes = [
            models.Index(fields=['customerEmail', 'status'])
        ]