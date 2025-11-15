from django.shortcuts import render
from .serializers import HeroSerializer, AboutusSerializer, ServiceSerializer, ServiceCardSerializer, WorksSerializer, WorksCardSerializer, ProductSerializer, ProductCardSerializer, ContactUsSerializer, ContactCardSerializer, ContactFormSerializer, ContactDetailsSerializer, FooterSerializer, CareerCardSerializer, CareersFormSerializer, ProductOptionSerializer
from .models import HeroModel, AboutusModel, ServiceModel, ServiceCardModel, WorksModel, WorksCardModel, ProductModel, ProductCardModel, ContactusModel, ContactCardModel, ContactFormModel, ContactDetailsModel, FooterModel, CareerCardModel, CareersFormModel, ProductOptionModel
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.decorators import api_view
from .permissions import ReadOnlyOrAdmin



# Create your views here.
class HeroView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        hero = HeroModel.objects.all()
        serializer = HeroSerializer(hero, many=True)
        return Response(serializer.data)
        
    def post(self, request):
        serializer = HeroSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        hero = HeroModel.objects.get(pk=pk)
        serializer = HeroSerializer(hero, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AboutusView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        aboutus = AboutusModel.objects.all()
        serializer = AboutusSerializer(aboutus, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = AboutusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        aboutus = AboutusModel.objects.get(pk=pk)
        serializer = AboutusSerializer(aboutus, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ServiceView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        service = ServiceModel.objects.all()
        serializer = ServiceSerializer(service, many=True)

        return Response(serializer.data)

    def post(self, request):
        serializer = AboutusSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        aboutus = AboutusModel.objects.get(pk=pk)
        serializer = AboutusSerializer(aboutus, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ServiceCardView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        servicecard = ServiceCardModel.objects.all()
        serializer = ServiceCardSerializer(servicecard, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = ServiceCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        servicecard = ServiceCardModel.objects.get(pk=pk)
        serializer = ServiceCardSerializer(servicecard, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorksView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        works = WorksModel.objects.all()
        serializer = WorksSerializer(works, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = WorksSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        works = WorksModel.objects.get(pk=pk)
        serializer = WorksSerializer(works, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class WorksCardView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        workscard = WorksCardModel.objects.all()
        serializer = WorksCardSerializer(workscard, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = WorksCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        workscard = WorksCardModel.objects.get(pk=pk)
        serializer = WorksCardSerializer(workscard, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        product = ProductModel.objects.all()
        serializer = ProductSerializer(product, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        product = ProductModel.objects.get(pk=pk)
        serializer = ProductSerializer(product, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductCardView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        productcard = ProductCardModel.objects.all()
        serializer = ProductCardSerializer(productcard, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        productcard = ProductCardModel.objects.get(pk=pk)
        serializer = ProductCardSerializer(productcard, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ContactUsView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        contact = ContactusModel.objects.all()
        serializer = ContactUsSerializer(contact, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactUsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        contact = ContactusModel.objects.get(pk=pk)
        serializer = ContactUsSerializer(contact, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ContactCardView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        contactcard = ContactCardModel.objects.all()
        serializer = ContactCardSerializer(contactcard, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        contactcard = ContactCardModel.objects.get(pk=pk)
        serializer = ContactCardSerializer(contactcard, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ContactFormView(APIView):
    def get(self, request):
        contactform = ContactFormModel.objects.all()
        serializer = ContactFormSerializer(contactform, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactFormSerializer(data=request.data)
        if seralizer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        contactform = ContactFormModel.objects.get(pk=pk)
        serializer = ContactFormSerializer(contactform, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ContactDetailsView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        contactdetails = ContactDetailsModel.objects.all()
        serializer = ContactDetailsSerializer(contactdetails, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ContactDetailsSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        contactdetails = ContactDetailsModel.objects.get(pk=pk)
        serializer = ContactDetailsSerializer(contactdetails, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class FooterView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        footer = FooterModel.objects.all()
        serializer = FooterSerializer(footer, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = FooterSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        footer = FooterModel.objects.get(pk=pk)
        serializer = FooterSerializer(footer, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CareerCardView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        careercard = CareerCardModel.objects.all()
        serializer = CareerCardSerializer(careercard, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = CareerCardSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        careercard = CareerCardModel.objects.get(pk=pk)
        serializer = CareerCardSerializer(careercard, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CareersFormView(APIView):
    def get(self, request):
        careersform = CareersFormModel.objects.all()
        serializer = CareersFormSerializer(careersform, many=True, context={'request': request})
        return Response(serializer.data)

    def post(self, request):
        serializer = CareersFormSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def put(self, request, pk):
        careersform = CareersFormModel.objects.get(pk=pk)
        serializer = CareersFormSerializer(careersform, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProductOptionView(APIView):
    permission_classes = [ReadOnlyOrAdmin]
    def get(self, request):
        productoption = ProductOptionModel.objects.all()
        serializer = ProductOptionSerializer(productoption, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = ProductOptionSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


    def put(self, request, pk):
        productoption = ProductOptionModel.objects.get(pk=pk)
        serializer = ProductOptionSerializer(productoption, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        productoption = ProductOptionModel.objects.get(pk=pk)
        productoption.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



