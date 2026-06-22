from django.db import models

class Feature(models.Model):
    name = models.CharField(max_length=100)
    icon = models.ImageField(upload_to='features/', blank=True, null=True)

    def __str__(self):
        return self.name

class Tariff(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    price_monthly = models.DecimalField(max_digits=6, decimal_places=2, default=0)
    is_promo = models.BooleanField(default=False)
    promo_text = models.CharField(max_length=200, blank=True)

    internet_gb = models.DecimalField(max_digits=5, decimal_places=1)
    minutes = models.IntegerField()
    sms = models.IntegerField()
    unlimited_minutes_in_network = models.BooleanField(default=False)
    unlimited_sms_in_network = models.BooleanField(default=False)

    features = models.ManyToManyField(Feature, blank=True)

    def __str__(self):
        return self.name