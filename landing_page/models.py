from django.db import models
from django.core.exceptions import ValidationError

# Create your models here.


class HeroModel(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()

    def save(self, *args, **kwargs):
        if not self.pk and HeroModel.objects.exists():
            raise ValidationError("Only one HeroModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class AboutusModel(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='aboutus/')
    experience_year = models.IntegerField()
    experience_text = models.CharField(max_length=200)

    def save(self, *args, **kwargs):
        if not self.pk and AboutusModel.objects.exists():
            raise ValidationError("Only one AboutusModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ServiceModel(models.Model):
    title = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.pk and ServiceModel.objects.exists():
            raise ValidationError("Only one ServiceModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ServiceCardModel(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='services/')

    def __str__(self):
        return self.title

class ProductModel(models.Model):
    title = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.pk and ProductModel.objects.exists():
            raise ValidationError("Only one ProductModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ProductOptionModel(models.Model):
    title = models.CharField(max_length=255)

    def __str__(self):
        return self.title

class ProductCardModel(models.Model):
    image = models.ImageField(upload_to='products/')
    title = models.CharField(max_length=255)
    option = models.ForeignKey(ProductOptionModel, on_delete=models.CASCADE)
    description = models.TextField()

    def __str__(self):
        return self.title

class WorksModel(models.Model):
    title = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.pk and WorksModel.objects.exists():
            raise ValidationError("Only one WorksModel instance is allowed.")
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title

class WorksCardModel(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    image = models.ImageField(upload_to='works/')
    link = models.URLField(max_length=500)

    def __str__(self):
        return self.title


class ContactusModel(models.Model):
    title = models.CharField(max_length=255)

    def save(self, *args, **kwargs):
        if not self.pk and ContactusModel.objects.exists():
            raise ValidationError("Only one ContactusModel instance is allowed.")    
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title

class ContactCardModel(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    link = models.URLField(max_length=500)

    def save(self, *args, **kwargs):
        if not self.pk and ContactCardModel.objects.exists():
            raise ValidationError("Only one ContactCardModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

class ContactFormModel(models.Model):
    fname = models.CharField(max_length=255)
    lname = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    mobile = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return self.mobile

class ContactDetailsModel(models.Model):
    mobile = models.CharField(max_length=15)
    email = models.EmailField(max_length=100)
    address = models.TextField()

    def __str__(self):
        return self.mobile

class FooterModel(models.Model):
    description = models.TextField()

    def save(self, *args, **kwargs):
        if not self.pk and FooterModel.objects.exists():
            raise ValidationError("Only one FooterModel instance is allowed.")
        super().save(*args, **kwargs)

    def __str__(self):
        return self.description

class CareerCardModel(models.Model):
    choices = (
        ('active', 'Active'),
        ('expired', 'Expired'),
    )
    title = models.CharField(max_length=255)
    description = models.TextField()
    posted_date = models.DateField(auto_now_add=True)
    last_date = models.DateField()
    status = models.CharField(max_length=10, choices=choices, default='active')

    def __str__(self):
        return self.title

class CareersFormModel(models.Model):
    location_choices = (
        ('', 'Select'),
        ('Thiruvananthapuram', 'Thiruvananthapuram'),
        ('Kollam', 'Kollam'),
        ('Pathanamthitta', 'Pathanamthitta'),
        ('Alappuzha', 'Alappuzha'),
        ('Kottayam', 'Kottayam'),
        ('Idukki', 'Idukki'),
        ('Ernakulam', 'Ernakulam'),
        ('Thrissur', 'Thrissur'),
        ('Palakkad', 'Palakkad'),
        ('Malappuram', 'Malappuram'),
        ('Kozhikode', 'Kozhikode'),
        ('Wayanad', 'Wayanad'),
        ('Kannur', 'Kannur'),
        ('Kasaragod', 'Kasaragod'),
        ('Out of Kerala', 'Out of Kerala'),
        ('Out of India', 'Out of India'),
    )

    experience_choices = (
        ('', 'Select'),
        ('Fresher', 'Freshser'),
        ('0-1', '0-1'),
        ('1-3', '1-3'),
        ('3+', '3+'),
    )

    full_name = models.CharField(max_length=255)
    email = models.EmailField(max_length=255)
    qualification = models.CharField(max_length=255)
    location = models.CharField(max_length=255, choices=location_choices)
    experience = models.CharField(max_length=255, choices=experience_choices)
    linkedin = models.URLField(max_length=500)
    portfolio = models.URLField(max_length=500)
    resume = models.FileField(upload_to='resumes/')
    mobile = models.CharField(max_length=15)
    message = models.TextField()

    def __str__(self):
        return self.full_name
