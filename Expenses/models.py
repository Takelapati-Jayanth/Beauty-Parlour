from django.db import models
# Create your models here.
class Expenses(models.Model):
    exp_no=models.AutoField(primary_key=True)
    exp_cause=models.CharField(max_length=100)
    exp_price=models.DecimalField(max_digits=20,decimal_places=2)
    date=models.DateTimeField(auto_now_add=True)