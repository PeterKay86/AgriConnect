from django.db import models

Class Order (models.Model):
    order_id = models.AutoField(primary_key=True)
    request = models.OneToOneField(Request, on_delete=models.CASCADE)
    farmer = models.ForeignKey('farmer.Farmer', on_delete=models.CASCADE)
    buyer = models.ForeignKey('buyer.Buyer', on_delete=models.CASCADE)
    transporter = models.ForeignKey('transporter.Transporter', on_delete=models.CASCADE)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default='Pending')
    
    def __str__(self):
         return f"Order {self.order_id} - {self.status}"
   

# Additional fields and methods can be added as needed          