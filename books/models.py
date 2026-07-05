from django.db import models

# Create your models here.

class Book(models.Model):
    CHOISE_JANR = (
        ('badiy', 'Badiy'),
        ('ilmiy', 'Ilmiy'),
        ('tarixiy', 'Tarixiy')
    )



    title = models.CharField(max_length=120)
    desc = models.TextField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    author = models.CharField(max_length=12 ,null=True,blank=True)
    janr = models.CharField(max_length=8, choices=CHOISE_JANR, null=True)


    def __str__(self):
        return self.title