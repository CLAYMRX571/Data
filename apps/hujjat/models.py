from django.db import models

class Texnika(models.Model):
    sana = models.DateField(blank=True, null=True)
    status = models.CharField(max_length=255)
    summa = models.BigIntegerField(default=1)
    turi = models.CharField(max_length=255)
    texnika_nomi = models.CharField(max_length=255)
    egasi = models.CharField(max_length=255)
    telefon_raqami = models.CharField(max_length=100)
    qabul_qiluvchi = models.CharField(max_length=255)
    bajaruvchi = models.TextField()
    tamirlangan_qismi = models.CharField(max_length=100)
    rasxod = models.CharField(max_length=200)
    tolov_turi = models.CharField(max_length=200)

    def __str__(self):
        return self.texnika_nomi
