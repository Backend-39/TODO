from django.db import models

class Student(models.Model):
    ism=models.CharField(max_length=100)
    yosh=models.IntegerField(null=True,blank=True)
    kurs=models.SmallIntegerField(null=True,blank=True)

    def __str__(self):
        return self.ism

class Reja(models.Model):
    sarlavha=models.CharField(max_length=100)
    batafsil=models.TextField(null=True,blank=True)
    sana=models.DateTimeField()
    bajarildi=models.BooleanField(default=False)
    student=models.ForeignKey(Student,on_delete=models.SET_NULL,null=True,blank=True)

    class Meta:
        verbose_name_plural="Rejalar"
    
    def __str__(self):
        return self.sarlavha