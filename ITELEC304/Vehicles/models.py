from django.db import models


class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()
    
    def vehicle_info(self):
        return f"{self.brand} costs {self.price}"
    
    class Meta:
        verbose_name_plural = "Vehicles"

    def __str__(self):
        return f"{self.brand} - {self.price}"
    

class Car(Vehicle):
    doors = models.IntegerField()
    
    def vehicle_info(self):
        return f"{self.brand} costs {self.price} and has {self.doors} doors." 
    
    def __str__(self):
        return f"{self.brand} Car ({self.doors} doors)"

class Motorcycle(Vehicle):
    helmet_included = models.BooleanField()
    
    def vehicle_info(self):
        return f"{self.brand} costs {self.price} and helmet included: {self.helmet_included}"
    
    def __str__(self):
        return f"{self.brand} Motorcycle"