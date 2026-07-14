from django.db import models
class Film(models.Model):
    title = models.CharField(max_length=255)
    director = models.CharField(max_length=255)
    price  = models.DecimalField(max_digits=10, decimal_places=2)
    def __str__(self):
        return self.title