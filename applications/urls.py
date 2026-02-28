from django.urls import path 
from . import views 

app_name = "applications"
urlpatterns = [
    path("", views.appliscation_list, name='list'),

    path("followups/", views.followups, name = "followups"),
    
    path("companies/", views.company_list, name = "company_list"),
    path("companies/add/", views.company_create, name = "company_create"),
    path("companies/<int:pk>/edit/", views.company_update, name="company_update"),
    path("companies/<int:pk>/delete/", views.company_delete, name="company_delete"), 

]
