from django.db import models

class Book(models.Model):
    CATEGORY_CHOICES = [
        ('Badiiy', 'Badiiy'),
        ('Romantik', 'Romantik'),
        ('Fantastika', 'Fantastika'),
        ('Detektiv', 'Detektiv'),
        ('Tarixiy', 'Tarixiy'),
        ('Biznes', 'Biznes'),
    ]



    ktob = models.ImageField(upload_to='book/')
    nomi = models.CharField(max_length=200)
    Yozuvchi = models.CharField(max_length=200 )
    kategoriya = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    tavsifi = models.TextField(blank=True)
    rrating = models.FloatField(default=0)
    pdf = models.FileField(upload_to='pdfs/', blank=True, null=True)

    
    def __str__(self):
        return self.nomi
    
    


class Book1(models.Model):
    ktob1 = models.ImageField(upload_to='book/')
    nomi1 = models.CharField(max_length=200)
    Yozuvchi1 = models.CharField(max_length=200)
    tavsifi1 = models.TextField(blank=True)
    rating1 = models.IntegerField(default=0)
    pdf1 = models.FileField(upload_to='pdfs/', blank=True, null=True)

    def __str__(self):
        return self.nomi1


        
from django.db import models


class Kitob(models.Model):
    nomi = models.CharField(max_length=200, verbose_name="Kitob nomi")
    tavsif = models.TextField(blank=True, verbose_name="Kitob haqida")
    narx = models.PositiveIntegerField(verbose_name="Narxi")
    rasm_url = models.URLField(blank=True, verbose_name="Kitob rasmi")
    belgi = models.CharField(max_length=30, blank=True, verbose_name="Kitob belgisi")
    faol = models.BooleanField(default=True, verbose_name="Saytda ko‘rsatish")
    qoshilgan_sana = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Qo‘shilgan sana"
    )

    class Meta:
        verbose_name = "Kitob"
        verbose_name_plural = "Kitoblar"
        ordering = ["-qoshilgan_sana"]

    def __str__(self):
        return self.nomi
