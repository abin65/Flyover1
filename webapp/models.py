from django.db import models
from adminapp.models import institutionsdb
from institution_app.models import Course, Jobdb, Programdb, Internshipdb

# Create your models here.

class registrationdb(models.Model):
    reg_username = models.CharField(max_length=100,null=True,blank=True)
    reg_password = models.CharField(max_length=100,null=True,blank=True)
    reg_confirm_password = models.CharField(max_length=100,null=True,blank=True)
    reg_email = models.EmailField(max_length=100,null=True,blank=True)

class contactdb(models.Model):
    contact_name = models.CharField(max_length=100,null=True,blank=True)
    contact_email = models.CharField(max_length=100,null=True,blank=True)
    contact_subject = models.CharField(max_length=100,null=True,blank=True)
    contact_message = models.CharField(max_length=100,null=True,blank=True)

class Favorite(models.Model):
    user_name = models.CharField(max_length=100)
    institution = models.ForeignKey(institutionsdb, on_delete=models.CASCADE)

    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)
    job = models.ForeignKey(Jobdb, on_delete=models.CASCADE, null=True, blank=True)
    program = models.ForeignKey(Programdb, on_delete=models.CASCADE, null=True, blank=True)
    internship = models.ForeignKey(Internshipdb, on_delete=models.CASCADE, null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user_name

class Feedback(models.Model):
    user_name = models.CharField(max_length=100)
    institution = models.ForeignKey(institutionsdb, on_delete=models.CASCADE)

    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)
    job = models.ForeignKey(Jobdb, on_delete=models.CASCADE, null=True, blank=True)
    program = models.ForeignKey(Programdb, on_delete=models.CASCADE, null=True, blank=True)
    internship = models.ForeignKey(Internshipdb, on_delete=models.CASCADE, null=True, blank=True)

    rating = models.IntegerField()
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


