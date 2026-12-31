from django.db import models
from .validators import *

class purchaseDetails(models.Model):
    id = models.BigAutoField(primary_key=True)
    medicine_name = models.CharField(max_length=100)
    category = models.CharField(max_length=20)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    Totalprice = models.DecimalField(max_digits=10,decimal_places=2,default=0)
    CustomerName = models.CharField(max_length=100)
    mobile = models.CharField(max_length=100,validators=[phone_validator])
    email = models.CharField(validators=[email_validators],max_length=40)
    address = models.CharField(max_length=60)
    quantity = models.IntegerField()
    date = models.DateField()
    def save(self, *args, **kwargs):
          self.Totalprice = self.price * self.quantity
          super().save(*args, **kwargs)
    def __str__(self):
        return self.medicine_name
    
class Dealers(models.Model):
    
    id = models.BigAutoField(primary_key=True)
    dealerName = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=100,validators=[phone_validator],unique=True)
    email = models.CharField(max_length=100,unique=True)
    
    def __str__(self):
        return self.dealerName
    


class customerManagements(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    phone_number = models.CharField(max_length=10,validators=[phone_validator],unique=True)
    email = models.CharField(max_length=100,unique=True)
    password = models.CharField(
    max_length=20,
    validators=[password_validators],
    null=True,
    blank=True
)
    def __str__(self):
        return self.email
    


class employDetails(models.Model):
    id = models.BigAutoField(primary_key=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    dateOfjoin = models.DateField()
    address = models.CharField(max_length=100)
    phone_number =  models.CharField(max_length=100,validators=[phone_validator],unique=True)
    email =  models.CharField(max_length=100,unique=True)
    def __str__(self):
        return self.phone_number
    



class medicineDetails(models.Model):
   
    id = models.BigAutoField(primary_key=True)
    medicineId = models.IntegerField(unique=True)
    medicineName = models.CharField(max_length=100,unique=True)
    dealerName = models.CharField(max_length=100)
    price =  models.DecimalField(max_digits=10,decimal_places=2)
    stock =  models.IntegerField()
    description = models.CharField(max_length=100)

    def __str__(self):
        return self.medicineName
    

    