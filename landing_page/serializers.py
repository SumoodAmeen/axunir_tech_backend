from rest_framework import serializers
from .models import HeroModel, AboutusModel, ServiceModel, ServiceCardModel, WorksModel, WorksCardModel, ProductModel, ProductCardModel, ContactusModel, ContactCardModel, ContactFormModel, ContactDetailsModel, FooterModel, CareerCardModel, CareersFormModel, ProductOptionModel


class HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroModel
        fields = '__all__'

class AboutusSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutusModel
        fields = '__all__'

class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceModel
        fields = '__all__'
    
class ServiceCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceCardModel
        fields = '__all__'

class WorksSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorksModel
        fields = '__all__'
    
class WorksCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorksCardModel
        fields = '__all__'
        
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = '__all__'

class ProductOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductOptionModel
        fields = '__all__'
    
class ProductCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCardModel
        fields = '__all__'

class ContactUsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactusModel
        fields = '__all__'

class ContactCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactCardModel
        fields = '__all__'

    
class ContactFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactFormModel
        fields = '__all__'

class ContactDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactDetailsModel
        fields = '__all__'

class FooterSerializer(serializers.ModelSerializer):
    class Meta:
        model = FooterModel
        fields = '__all__'

class CareerCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareerCardModel
        fields = '__all__'

class CareersFormSerializer(serializers.ModelSerializer):
    class Meta:
        model = CareersFormModel
        fields = '__all__'






