from django.db import models

class TimeStampModel(models.Model):
    created = models.DateTimeField(auto_now_add=True)
    modified = models.DateTimeField(auto_now=True)
    isActive = models.BooleanField(default=True)

    class Meta:
        abstract = True
    def __str__(self):
        return self.name

class Insurer(TimeStampModel):
    name = models.CharField(max_length=120, unique=True)
    irdaiCode = models.CharField(max_length=32, unique=True)
    
    class Meta:
        ordering = ['name']
    def __str__(self):
        return self.name

class Policy(TimeStampModel):
    
    class Category(models.TextChoices):
        HEALTH = 'Health', 'health'
        TERM = 'TERM', 'Term'

    #Foreign Key 
    insurer = models.ForeignKey(Insurer, on_delete=models.CASCADE, related_name='policies')

    name = models.CharField(max_length=120, unique=True)
    policyType = models.CharField(max_length=20, choices=Category.choices)
    basePremium = models.DecimalField(max_digits=10, decimal_places=2)
    coverageAmount = models.DecimalField(max_digits=15, decimal_places=2)
    # If the value is -1 then it means there's no limit 
    # If its 0 then room rent isn't available in this policy
    roomRentLimit = models.DecimalField(max_digits=15, decimal_places=2, default=-1)
    copayPercentage = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    waitingPeriodinyears = models.SmallIntegerField(default=0)
    features = models.JSONField(default=dict, blank=True)

    class Meta:
        indexes = [
            models.Index(fields=['policyType','coverageAmount','waitingPeriodinyears'])
        ]
    def __str__(self):
        return f'{self.insurer.name} - {self.name}'