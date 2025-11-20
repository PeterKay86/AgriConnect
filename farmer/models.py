from django.db import models

Class Farmer(models.Model):
    farmer_id = models.AutoField(primary_key=True)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    farm_location = models.CharField(max_length=200)
    farm_size = models.DecimalField(max_digits=10, decimal_places=2)  # in acres
    crop_type = models.CharField(max_length=100)
    
    def __str__(self):
        return f"Farmer {self.farmer_id} - {self.user.name} farming {self.crop_type}"
        