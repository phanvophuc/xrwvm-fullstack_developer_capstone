from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

class CarMake(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class CarModel(models.Model):
    car_make = models.ForeignKey(CarMake, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    dealer_id = models.IntegerField(default=1)

    CAR_TYPES = [
        ("Sedan", "Sedan"),
        ("SUV", "SUV"),
        ("Wagon", "Wagon"),
        ("Hatchback", "Hatchback"),
        ("Coupe", "Coupe"),
        ("Truck", "Truck"),
        ("Other", "Other")
    ]

    type = models.CharField(max_length=30, choices=CAR_TYPES)
    year = models.IntegerField(validators=[
        MinValueValidator(2015),
        MaxValueValidator(2023)
    ])

    def __str__(self):
        return f"{self.car_make.name} {self.name}"
