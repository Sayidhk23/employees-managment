from django.db import models

# Create your models here.


class Department(models.Model):
    name = models.CharField(max_length=250)

    def __str__(self):
        return self.name


class Employee(models.Model):
    emp_id = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    department = models.ForeignKey(Department,on_delete=models.CASCADE)
    salary = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)
    status = models.CharField(max_length=8, choices=[('ACTIVE', 'Active'), ('INACTIVE', 'Inactive')],
                              default='ACTIVE')
