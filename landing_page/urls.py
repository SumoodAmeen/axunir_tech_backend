from django.urls import path
from .views import HeroView, AboutusView, ServiceView, ServiceCardView, WorksView, WorksCardView, ProductView, ProductCardView, ContactUsView, ContactCardView, ContactFormView, ContactDetailsView, FooterView, CareerCardView, CareersFormView, ProductOptionView

urlpatterns = [
    path('hero/', HeroView.as_view()),
    path('aboutus/', AboutusView.as_view()),
    path('service/', ServiceView.as_view()),
    path('servicecard/', ServiceCardView.as_view()),
    path('works/', WorksView.as_view()),
    path('workscard/', WorksCardView.as_view()),
    path('product/', ProductView.as_view()),
    path('productcard/', ProductCardView.as_view()),
    path('contactus/', ContactUsView.as_view()),
    path('contactcard/', ContactCardView.as_view()),
    path('contactform/', ContactFormView.as_view()),
    path('contactdetails/', ContactDetailsView.as_view()),
    path('footer/', FooterView.as_view()),
    path('careercard/', CareerCardView.as_view()),
    path('careersform/', CareersFormView.as_view()),
    path('productoption/', ProductOptionView.as_view()),
         
]