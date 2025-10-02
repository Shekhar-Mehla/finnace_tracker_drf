from django.db import models
from django.conf import settings

CHOICES = [
    ("ex", "expense"),
    ("in", "income"),
]

class TransactionModel(models.Model):
    type = models.CharField(max_length=2, choices=CHOICES)
    name = models.CharField(max_length=50)
    date = models.DateTimeField()
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE,
        related_name="transactions"
    )

    def __str__(self):
        return f"{self.name} - {self.get_type_display()} - {self.owner.email}"
