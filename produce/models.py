from django.db import models

Class Request (models.Model):
    request_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    produce = models.ForeignKey('produce.Produce', on_delete=models.CASCADE)
    quantity_requested = models.DecimalField(max_digits=10, decimal_places=2)  # in kg
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending')
    
    def __str__(self):
         return f"Request {self.request_id} - {self.status}"
     
    

# Additional fields and methods can be added as needed          