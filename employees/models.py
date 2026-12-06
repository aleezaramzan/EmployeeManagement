from django.db import models


class Department(models.Model):
    department_name = models.CharField(max_length=100)
    description = models.TextField()

    def __str__(self):
        return self.department_name


class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
