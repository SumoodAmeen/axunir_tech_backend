from rest_framework import serializers
from .models import (
    HeroModel, AboutusModel, ServiceModel, ServiceCardModel,
    WorksModel, WorksCardModel, ProductModel, ProductCardModel,
    ContactusModel, ContactCardModel, ContactFormModel, ContactDetailsModel,
    FooterModel, CareerCardModel, CareersFormModel, ProductOptionModel,
)


class AbsoluteUrlMixin:
    """
    Helper mixin to produce absolute URLs for FileField/ImageField.
    Usage: return self.build_absolute_file_url(obj, 'image')
    """
    def build_absolute_file_url(self, obj, field_name):
        field = getattr(obj, field_name, None)
        if not field:
            return None
        # field.url may raise ValueError if file not set
        try:
            url = field.url
        except Exception:
            return None

        # If url is already absolute (S3/Spaces), return as-is
        if url.startswith('http://') or url.startswith('https://'):
            return url

        # Otherwise build absolute using request in context
        request = self.context.get('request')
        if request is None:
            # fallback: return relative url
            return url
        return request.build_absolute_uri(url)


class HeroSerializer(serializers.ModelSerializer):
    class Meta:
        model = HeroModel
        fields = '__all__'


class AboutusSerializer(AbsoluteUrlMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = AboutusModel
        fields = '__all__'  # keeps image (relative) if you want; image_url added below

    def get_image_url(self, obj):
        return self.build_absolute_file_url(obj, 'image')


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = ServiceModel
        fields = '__all__'


class ServiceCardSerializer(AbsoluteUrlMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ServiceCardModel
        fields = '__all__'

    def get_image_url(self, obj):
        return self.build_absolute_file_url(obj, 'image')


class WorksSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorksModel
        fields = '__all__'


class WorksCardSerializer(AbsoluteUrlMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = WorksCardModel
        fields = '__all__'

    def get_image_url(self, obj):
        return self.build_absolute_file_url(obj, 'image')


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductModel
        fields = '__all__'


class ProductOptionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductOptionModel
        fields = '__all__'


class ProductCardSerializer(AbsoluteUrlMixin, serializers.ModelSerializer):
    image_url = serializers.SerializerMethodField()

    class Meta:
        model = ProductCardModel
        fields = '__all__'

    def get_image_url(self, obj):
        return self.build_absolute_file_url(obj, 'image')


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


class CareersFormSerializer(AbsoluteUrlMixin, serializers.ModelSerializer):
    resume_url = serializers.SerializerMethodField()

    class Meta:
        model = CareersFormModel
        fields = '__all__'

    def get_resume_url(self, obj):
        return self.build_absolute_file_url(obj, 'resume')
