from django.db import models
class Person(models.Model):
    photo= models.ImageField(upload_to='persons_mk', 
                             verbose_name= 'Upload photo')
    name = models.CharField(max_length = 25, 
                            verbose_name= 'Name')
    age= models.PositiveIntegerField(verbose_name= 'Age',
                                     default= 0)
    realm_choices = (
        ('Chui', 'Chui'),
        ('Osh', 'Osh'),
        ('Issyk-Kul', 'Issyk-Kul'),
        ('Naryn', 'Naryn'),
        ('Talas', 'Talas'),
    )
    realm = models.CharField(max_length=100, choices=realm_choices, default=' ',
                             verbose_name='Realm')
    profession = models.TextField(verbose_name= 'Profession', null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True, null=True)
    class Meta:
        verbose_name = 'Person from Kyrgyzstan'
        verbose_name_plural = 'Persons'
    def __str__(self):
        return self.name

class Weather(models.Model):
    city = models.CharField(max_length=100, verbose_name='City')
    temperature = models.FloatField(verbose_name='Temperature')
    description = models.CharField(max_length=255, verbose_name='Description')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Created At')

    class Meta:
        verbose_name = 'Weather'
        verbose_name_plural = 'Weather Records'

    def __str__(self):
        return f"{self.city} - {self.temperature}°C"