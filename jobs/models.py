from django.db import models

class Job(models.Model):
    companyname = models.CharField(max_length=100)
    jobrole = models.CharField(max_length=100)
    salary = models.IntegerField()
    posteddate = models.DateField(auto_now_add=True)
    isActive = models.BooleanField(default=True)
    def __str__(self):
        return self.companyname