from django.db import models

# Create your models here.
class institutionsdb(models.Model):
    institution_name = models.CharField(max_length=100,null=True,blank=True)
    institution_email = models.EmailField(max_length=100,null=True,blank=True)
    institution_password = models.CharField(max_length=100,null=True,blank=True)
    institution_phone = models.IntegerField(null=True,blank=True)
    institution_country = models.CharField(max_length=100,null=True,blank=True)
    institution_city = models.CharField(max_length=100,null=True,blank=True)
    institution_address = models.CharField(max_length=100,null=True,blank=True)
    institution_description = models.CharField(max_length=100,null=True,blank=True)
    institution_image_logo = models.ImageField(upload_to="image logo",null=True,blank=True)

