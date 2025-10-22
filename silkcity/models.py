from django.db import models

class Industry(models.Model):
    name = models.CharField(max_length=200)
    image = models.ImageField(upload_to='industries/')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

class Product(models.Model):
    name = models.CharField(max_length=200)
    category = models.CharField(max_length=100)
    cas_number = models.CharField(max_length=50, blank=True)
    description = models.TextField()
    image = models.ImageField(upload_to='products/')
    industry = models.CharField(max_length=100, blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']

class Client(models.Model):
    name = models.CharField(max_length=200)
    logo = models.ImageField(upload_to='clients/')
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']

class Career(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    interest = models.CharField(max_length=200)
    resume = models.FileField(upload_to='resumes/')
    about = models.TextField()
    accuracy_consent = models.BooleanField(default=False)
    data_consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

class Query(models.Model):
    full_name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    country_code = models.CharField(max_length=10, default='BD')
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    comments = models.TextField()
    privacy_consent = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']