from . import views 
from django.urls import path 

app_name = "applications"
urlpatterns = [
    path("", views.appliscation_list, name='list'),
    path("companies/", views.companies_list, name = "companies"),
    path("followups/", views.followups, name = "followups"),
]
