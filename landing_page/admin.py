from django.contrib import admin
from .models import (
    HeroModel,
    AboutusModel,
    ServiceModel,
    ServiceCardModel,
    WorksModel,
    WorksCardModel,
    ProductModel,
    ProductCardModel,
    ContactusModel,
    ContactCardModel,
    ContactFormModel,
    ContactDetailsModel,
    FooterModel,
    CareerCardModel,
    CareersFormModel,
    ProductOptionModel,
)

# Register your models here.


@admin.register(HeroModel)
class HeroModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not HeroModel.objects.exists()

@admin.register(AboutusModel)
class AboutusModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not AboutusModel.objects.exists()
        
@admin.register(ServiceModel)
class ServiceModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not ServiceModel.objects.exists()
        
admin.site.register(ServiceCardModel)

@admin.register(WorksModel)
class WorksModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not WorksModel.objects.exists()
        
@admin.register(WorksCardModel)
class WorksCardModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not WorksCardModel.objects.exists()
        
@admin.register(ProductModel)
class ProductModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not ProductModel.objects.exists()
        
admin.site.register(ProductCardModel)
@admin.register(ContactusModel)
class ContactusModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not ContactusModel.objects.exists()
        
@admin.register(ContactCardModel)
class ContactCardModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not ContactCardModel.objects.exists()
        
admin.site.register(ContactFormModel)
admin.site.register(ContactDetailsModel)
@admin.register(FooterModel)
class FooterModelAdmin(admin.ModelAdmin):

    def has_add_permission(self, request):
        # Allow adding only if no instance exists
        return not FooterModel.objects.exists()
        
admin.site.register(CareerCardModel)
admin.site.register(CareersFormModel)
admin.site.register(ProductOptionModel)
