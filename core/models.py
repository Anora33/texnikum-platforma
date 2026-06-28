from django.db import models
from django.contrib.auth.models import User

class Texnikum(models.Model):
    nomi = models.CharField(max_length=200)
    manzili = models.TextField()
    telefon = models.CharField(max_length=20, blank=True)
    def __str__(self): return self.nomi

class Kasb(models.Model):
    KATEGORIYA = [
        ('avto', 'Avtomobil'),
        ('qurilish', 'Qurilish'),
        ('ishlab', 'Ishlab chiqarish'),
        ('akt', 'AKT'),
        ('xizmat', 'Xizmat'),
    ]
    nomi = models.CharField(max_length=100)
    kategoriya = models.CharField(max_length=20, choices=KATEGORIYA)
    tavsifi = models.TextField(blank=True)
    def __str__(self): return self.nomi

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    texnikum = models.ForeignKey(Texnikum, on_delete=models.CASCADE)
    kasb = models.ForeignKey(Kasb, on_delete=models.CASCADE)
    kurs = models.IntegerField(choices=[(i, f'{i}-kurs') for i in range(1,5)])
    tel_raqam = models.CharField(max_length=20)
    def __str__(self): return self.user.username

class IshBeruvchi(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    kompaniya_nomi = models.CharField(max_length=200)
    tel_raqam = models.CharField(max_length=20)
    manzil = models.TextField()
    def __str__(self): return self.kompaniya_nomi

class AmaliyIsh(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='amaliy_ishlar')
    nomi = models.CharField(max_length=200)
    tavsifi = models.TextField()
    rasm1 = models.ImageField(upload_to='amaliy_ishlar/')
    rasm2 = models.ImageField(upload_to='amaliy_ishlar/', blank=True, null=True)
    rasm3 = models.ImageField(upload_to='amaliy_ishlar/', blank=True, null=True)
    video_url = models.URLField(blank=True)
    yaratilgan_sana = models.DateTimeField(auto_now_add=True)
    korishlar_soni = models.IntegerField(default=0)
    def __str__(self): return self.nomi

class Baho(models.Model):
    amaliy_ish = models.ForeignKey(AmaliyIsh, on_delete=models.CASCADE, related_name='baholar')
    ish_beruvchi = models.ForeignKey(IshBeruvchi, on_delete=models.CASCADE)
    ball = models.IntegerField(choices=[(i, f'{i} yulduz') for i in range(1,6)])
    izoh = models.TextField(blank=True)
    class Meta:
        unique_together = ['amaliy_ish', 'ish_beruvchi']

class IshTaklifi(models.Model):
    amaliy_ish = models.ForeignKey(AmaliyIsh, on_delete=models.CASCADE, related_name='takliflar')
    ish_beruvchi = models.ForeignKey(IshBeruvchi, on_delete=models.CASCADE)
    xabar = models.TextField()
    holat = models.CharField(max_length=20, default='yuborilgan')