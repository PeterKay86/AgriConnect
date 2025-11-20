from django.db import models

Class Buyer(models.Model):
    buyer_id =models.AutoField(primary_key=True)
    user = models.ForeignKey('user.User', on_delete=models.CASCADE)
    region = models.CharField(max_length=100)
    
    def __str__(self):
        return f"Buyer {self.buyer_id} - {self.user.name} from {self.region}"
    
    
  


# Additional fields and methods can be added as needed          