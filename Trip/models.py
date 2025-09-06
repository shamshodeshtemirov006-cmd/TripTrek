from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='profile_images/', default='default.jpg')
    phone = models.CharField(max_length=20, blank=True, null=True)
    bio = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.user.username
    

class Status(models.Model):
    status_uz = models.CharField(max_length=100)
    status_en = models.CharField(max_length=100, blank=True, null=True)
    status_ru = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.status_uz
    
class Country(models.Model):
    country_uz = models.CharField(max_length=100)
    country_en = models.CharField(max_length=100, blank=True, null=True)
    country_ru = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.country_uz
    
class City(models.Model):
    city_uz = models.CharField(max_length=100)
    city_en = models.CharField(max_length=100, blank=True, null=True)
    city_ru = models.CharField(max_length=100, blank=True, null=True)
    country = models.ForeignKey(Country, on_delete=models.CASCADE)

    def __str__(self):
        return self.city_uz
    
class Places(models.Model):
    title_uz = models.CharField(max_length=100, blank=True, null=True)
    title_en = models.CharField(max_length=100, blank=True, null=True)
    title_ru = models.CharField(max_length=100, blank=True, null=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    description_uz = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    description_ru = models.TextField(blank=True, null=True)
    image_1= models.ImageField(upload_to='images/')
    image_2= models.ImageField(upload_to='images/')
    updated_date = models.DateTimeField(auto_now_add=True, null=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)

    views_count = models.IntegerField(default=0, blank=True, null=True)
    

    def __str__(self):
        return self.title_uz
    
class Tours(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tours', null=True, blank=True)
    title_uz = models.CharField(max_length=100, blank=True, null=True)
    title_en = models.CharField(max_length=100, blank=True, null=True)
    title_ru = models.CharField(max_length=100, blank=True, null=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField()
    description_uz = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    description_ru = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='images/')

    def __str__(self):
        return self.title_uz or "No title"
    
class Hotels(models.Model):
    title_uz = models.CharField(max_length=100, blank=True, null=True)
    title_en = models.CharField(max_length=100, blank=True, null=True)
    title_ru = models.CharField(max_length=100, blank=True, null=True)
    description_uz = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    description_ru = models.TextField(blank=True, null=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    image_1= models.ImageField(upload_to='images/', blank=True, null=True)
    image_2 = models.ImageField(upload_to='images/', blank=True, null=True)
    updated_date = models.DateTimeField(auto_now_add=True, null=True)
    views_count = models.IntegerField(default=0, blank=True, null=True)

    def __str__(self):
        return self.title_uz or "No title"

class Restaurants(models.Model):
    title_uz = models.CharField(max_length=100, blank=True, null=True)
    title_en = models.CharField(max_length=100, blank=True, null=True)
    title_ru = models.CharField(max_length=100, blank=True, null=True)
    description_uz = models.TextField(blank=True, null=True)
    description_en = models.TextField(blank=True, null=True)
    description_ru = models.TextField(blank=True, null=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)
    image_1 = models.ImageField(upload_to='images/', blank=True, null=True)
    image_2 = models.ImageField(upload_to='images/', blank=True, null=True)
    created_date = models.DateTimeField(auto_now_add=True, null=True)
    views_count = models.IntegerField(default=0, blank=True, null=True)

    def __str__(self):
        return self.title_uz or "No title"
    

class Expenses(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='expenses', null=True, blank=True)
    title_uz = models.CharField(max_length=100)
    title_en = models.CharField(max_length=100, blank=True, null=True)
    title_ru = models.CharField(max_length=100, blank=True, null=True)
    price = models.PositiveIntegerField(blank=True, null=True)
    comment_uz = models.CharField(max_length=100 ,verbose_name='Izoh')
    comment_en = models.CharField(max_length=100, blank=True, null=True)
    comment_ru = models.CharField(max_length=100, blank=True, null=True)
    added_date = models.DateTimeField(auto_now_add=True)
    status = models.ForeignKey(Status, on_delete=models.CASCADE)

    def __str__(self):
        return self.title_uz
    

class Favorite(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='favorites')
    place = models.ForeignKey(Places, on_delete=models.CASCADE, related_name='favorited_by')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'place')  # Bitta joy bir marta sevimli bo‘lishi mumkin

    def __str__(self):
        return f"{self.user.username} ♥ {self.place.title_uz}"
    

class Comment(models.Model):
    place = models.ForeignKey(Places, on_delete=models.CASCADE, related_name='comments', null=True, blank=True)
    hotel = models.ForeignKey(Hotels, on_delete=models.CASCADE, related_name='comments', null=True, blank=True)
    restaurant = models.ForeignKey(Restaurants, on_delete=models.CASCADE, related_name='comments', null=True, blank=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        title = None
        if self.place:
            title = self.place.title_uz
        elif self.hotel:
            title = self.hotel.title_uz
        elif self.restaurant:
            title = self.restaurant.title_uz
        else:
            title = "No associated object"

        return f"{self.user.username} → {title}"
    
    