from django.db import models

Class Transporter(models.Model):
    transporter_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone_number = models.CharField(max_length=15, unique=True)
    
    def __str__(self):
         return self.name
   

# Additional fields and methods can be added as needed          