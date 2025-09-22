from . import views
from django.urls import path


urlpatterns = [
    path('',views.home,name="home"),
    path('all-on-6/',views.allon6,name="allon6"),
    path('all-on-4/',views.allon4,name="allon4"),
    path('hollywoodsmile/',views.hollywoodsmile,name="hollywoodsmile"),
    path('dentalaligners/',views.dentalaligners,name="dentalaligners"),
    path('about-us/',views.about,name="about"),
    path('contact/',views.contact,name="contact")
]