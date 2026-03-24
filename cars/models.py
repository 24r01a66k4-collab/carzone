from django.db import models



class Car(models.Model):
    title = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.IntegerField()
    mileage = models.IntegerField()
    fuel_type = models.CharField(max_length=50)
    description = models.TextField()
    photo = models.ImageField(upload_to='cars/')
    is_featured = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title