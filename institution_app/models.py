from django.db import models
from adminapp.models import institutionsdb


# Create your models here.

class Course(models.Model):
    institution = models.ForeignKey(
        institutionsdb,
        on_delete=models.CASCADE,
        related_name="courses"
    )
    course_name = models.CharField(max_length=150)
    course_description = models.TextField()
    course_duration = models.CharField(max_length=50)  # Example: 6 Months
    course_fees = models.DecimalField(max_digits=10, decimal_places=2)
    course_image = models.ImageField(upload_to="courses/", null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.course_name

class Jobdb(models.Model):
    institution = models.ForeignKey(
        institutionsdb,
        on_delete=models.CASCADE,
        related_name="jobs"
    )
    job_title = models.CharField(max_length=200)
    job_description = models.TextField()
    job_location = models.CharField(max_length=200)
    job_salary = models.CharField(max_length=100, null=True, blank=True)

    job_type = models.CharField(max_length=100)  # no choices, simple text field
    deadline = models.DateField()
    job_image = models.ImageField(upload_to="job_images/", null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.job_title

class Programdb(models.Model):
    institution = models.ForeignKey(
        institutionsdb,
        on_delete=models.CASCADE,
        related_name="programs"
    )
    program_name = models.CharField(max_length=200)
    program_description = models.TextField()
    program_duration = models.CharField(max_length=100)   # Eg: 1 Year / 6 Months
    program_fee = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    program_image = models.ImageField(upload_to="program_images/", null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.program_name

class Internshipdb(models.Model):
    institution = models.ForeignKey(
        institutionsdb,
        on_delete=models.CASCADE,
        related_name="internships"
    )
    internship_title = models.CharField(max_length=200)
    internship_description = models.TextField()
    internship_location = models.CharField(max_length=200)
    internship_duration = models.CharField(max_length=100)
    internship_stipend = models.CharField(max_length=100, null=True, blank=True)
    deadline = models.DateField()
    internship_image = models.ImageField(upload_to="internship_images/", null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.internship_title




