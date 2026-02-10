from django.db import models


class Name(models.Model):
    GENDER_CHOICES = (
        ('M', 'Мужское'),
        ('F', 'Женское'),
    )

    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    meaning = models.TextField()
    likes = models.PositiveIntegerField(default=0)
    popularity = models.IntegerField(default=0)

    def __str__(self):
        return self.name
