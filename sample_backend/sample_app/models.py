from django.db import models

# Create your models here.
RELATION_SHIP = [
    ('Relative','Relative'),
    ('Friend','Friend'),
    ('Neighbor','Neighbor')
]

PAYMENT_METHOD = [
    ('Cash', 'Cash'),
    ('Gpay', 'Gpay'),
    ('PhonePe', 'PhonePe'),
    ('Paytm', 'Paytm')
]

RECEIVED = 'RECEIVED'
GIVEN = 'GIVEN'
TRANSACTION_TYPE = [
    (RECEIVED, 'Moi Received'),
    (GIVEN, 'Moi Given'),
]

class Employee(models.Model):
    name = models.CharField(max_length=100,null=True)
    mobile = models.CharField(max_length=10,blank=True,null=True)
    email = models.EmailField(unique=True,null=True)
    job = models.CharField(max_length=100,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class NewMember(models.Model):
    name = models.CharField(max_length=100,null=True)
    phonenumber = models.CharField(max_length=15,blank=True,null=True)
    relationship_name = models.CharField(max_length=100,blank=True,null=True)
    relation = models.CharField(max_length=100,choices=RELATION_SHIP,blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class FunctionEvent(models.Model):
    event_name = models.CharField(max_length=100,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.event_name

class MoiTransaction(models.Model):
    member = models.ForeignKey(NewMember,on_delete=models.PROTECT,related_name='transactions')
    function = models.ForeignKey(FunctionEvent,on_delete=models.PROTECT,related_name='transactions')
    transaction_type = models.CharField(max_length=10,choices=TRANSACTION_TYPE)
    amount = models.DecimalField(max_digits=12,decimal_places=2)
    payment_method = models.CharField(max_length=50,choices=PAYMENT_METHOD)
    place = models.TextField(blank=True,null=True)
    function_date = models.DateField(blank=True,null=True)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.member.name} - {self.amount}"
