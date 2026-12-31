from django.db import models

# Create your models here.
class Services(models.Model):
    service_no=models.AutoField(primary_key=True)
    coustmer_name=models.CharField(max_length=20)
    coustmer_mobile=models.CharField(max_length=10)
    service_type=models.CharField(max_length=20)
    service_amount=models.DecimalField(max_digits=10,decimal_places=2)
    date=models.DateTimeField(auto_now_add=True)

