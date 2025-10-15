from django.db import models
from django.contrib.postgres.fields import ArrayField

class Game(models.Model):
    title          = models.CharField(max_length=255)
    vendor         = models.CharField(max_length=50)
    platforms      = ArrayField(models.CharField(max_length=20), default=list, blank=True)
    rating         = models.CharField(max_length=50, blank=True)
    link           = models.URLField(unique=True)
    original_price = models.FloatField(null=True, blank=True)
    selling_price  = models.FloatField(null=True, blank=True)
    discount       = models.FloatField(default=0.0)             
    release_date   = models.CharField(max_length=50, blank=True)
    created_at     = models.DateTimeField(auto_now_add=True)
    updated_at     = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["title"]),
            models.Index(fields=["vendor"]),
            models.Index(fields=["selling_price"]),
        ]

    def __str__(self):
        return self.title