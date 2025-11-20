from django.db import models

Class Request(models.Model):
   STATUS_CHOICES = [
       ('Pending', 'Pending'),
       ('Approved', 'Approved'),
       ('Rejected', 'Rejected'),
       ('Converted', 'Converted to Order'),
   ]
    request_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    produce = models.ForeignKey('produce.Produce', on_delete=models.CASCADE)
    quantity_requested =models.PositiveIntegerField()
    request_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
    def __str__(self):
        return f"Request {self.request_id} - {self.name} - {self.status}"
   

# Additional fields and methods can be added as needed     