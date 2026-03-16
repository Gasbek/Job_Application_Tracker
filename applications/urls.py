from django.urls import path 
from . import views 

app_name = "applications"
urlpatterns = [
    path("", views.application_list, name='list'),

    path("followups/", views.followups, name = "followups"),

    path("companies/", views.company_list, name = "company_list"),
    path("companies/add/", views.company_create, name = "company_create"),
    path("companies/<int:pk>/edit/", views.company_update, name="company_update"),
    path("companies/<int:pk>/delete/", views.company_delete, name="company_delete"), 



    path("applications/", views.application_list, name="application_list"),
    path("applications/create/", views.application_create, name="application_create"),
    path("applications/<int:pk>/", views.application_detail, name="application_detail"),
    path("applications/<int:pk>/edit/", views.application_update, name="application_update"),
    path("applications/<int:pk>/delete/", views.application_delete, name="application_delete"),

    path("pipeline/", views.pipeline, name = "pipeline"),
    path("applications/<int:pk>/status/<str:status>/", views.change_status, name="change_status"),

    path("followups/", views.followups, name = "followups"),
    path( 
        "followups/<int:pk>/mark_followed_up/",
         views.mark_followed_up,
         name = "mark_followed_up",
    )


]

