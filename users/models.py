from django.db import models


STATUS_choice=[('Pending', 'Pending'),('Approved', 'Approved'),('Rejected','Rejected')]

class franchise(models.Model):
    id=models.AutoField(primary_key=True)
    franchise_name=models.CharField(max_length=30)
    started_from=models.CharField(max_length=20)
    city=models.CharField(max_length=20)
    state=models.CharField(max_length=20)
    address1=models.CharField(max_length=20)
    franchise_store=models.ImageField(upload_to='franchise_stores/')
    username=models.CharField(max_length=30)
    password=models.CharField(max_length=20)
    contact_no=models.CharField(max_length=15)
    email=models.EmailField(max_length=50,unique=True)
    city=models.CharField(max_length=20)
    address2=models.TextField()
    profile_picture=models.ImageField(upload_to='franchise_profile/',blank=True,null=True)
    aadhar_picture=models.ImageField(upload_to='franchise_aadhar/',blank=True,null=True)
    bank_name=models.CharField(max_length=20)
    ifsc_code=models.CharField(max_length=20)
    account_number=models.IntegerField()
    passbook_print=models.ImageField(upload_to='franchise_passbook/',blank=True,null=True)
    payment_amount=models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    payment_status=models.CharField(max_length=20,default='pending')
    approval_status=models.CharField(max_length=20,choices=STATUS_choice,default='pending')
    create_date=models.DateField(auto_now_add=True)

class agent_registration(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=20)
    contact_no=models.CharField(max_length=15)
    email=models.EmailField(max_length=20)
    city=models.CharField(max_length=20)
    address=models.TextField()
    profile_picture=models.ImageField(upload_to='franchise_profile/',blank=True,null=True)
    aadhar_picture=models.ImageField(upload_to='franchise_aadhar/',blank=True,null=True)
    bank_name=models.CharField(max_length=20)
    ifsc_Code=models.CharField(max_length=20)
    account_number=models.IntegerField()
    passbook_print=models.ImageField(upload_to='franchise_passbook/',blank=True,null=True)

class generation_Form(models.Model):
    id=models.AutoField(primary_key=True)
    agent_id=models.CharField(max_length=10)
    franchise_id=models.CharField(max_length=10)
    name=models.CharField(max_length=20)
    email=models.EmailField(max_length=20)
    contact_number=models.CharField(max_length=15)
    City=models.CharField(max_length=20)
    State=models.CharField(max_length=20)
    Service=models.CharField(max_length=20)
    Description=models.CharField(max_length=20)
    
class franchise_verification(models.Model):
    id=models.AutoField(primary_key=True)
    person_id=models.CharField(max_length=20)
    registration_fee=models.IntegerField()
    transaction_number=models.IntegerField()
    mode_of_payment=models.CharField(max_length=20)
    date_of_register=models.CharField(max_length=20)
    category=models.CharField(max_length=20)

class adminlogin(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=20)
    password=models.CharField(max_length=20)

class franchiselogin(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=20)
    password=models.CharField(max_length=20)

class agentlogin(models.Model):
    id=models.AutoField(primary_key=True)
    username=models.CharField(max_length=20)
    password=models.CharField(max_length=20)

class franchiseadd_agent(models.Model):
    id=models.AutoField(primary_key=True)
    franchise_id=models.CharField(max_length=20)
    username=models.CharField(max_length=20)
    password=models.CharField(max_length=30)
    contact_no=models.CharField(max_length=20)
    email=models.EmailField(max_length=50)
    city=models.CharField(max_length=20)
    address=models.CharField(max_length=30)
    profile_pictures=models.ImageField(upload_to='franchise_profile/',blank=True,null=True)
    aadhar_pictures=models.ImageField(upload_to='franchise_aadhar/',blank=True,null=True)
    bank_name=models.CharField(max_length=20)
    ifsc_code=models.CharField(max_length=20)
    account_number=models.CharField(max_length=20)
    passbook_print=models.ImageField(upload_to='franchise_passbook/',blank=True,null=True)

# Create your models here.
