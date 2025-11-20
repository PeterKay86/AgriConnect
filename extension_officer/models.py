from django.db import models

Class ExtensionOfficer(models.Model):
    officer_id = models.AutoField(primary_key=True)
    name = models.ForeignKey('user.User', on_delete=models.CASCADE)
    phone_number = models.CharField(max_length=15, unique=True)
    region_assigned = models.CharField(max_length=100)
    
    def __str__(self):
         return self.name
     