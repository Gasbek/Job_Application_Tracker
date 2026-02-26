from django.contrib import admin
from django.urls import path, include
from applications.views import home

urlpatterns = [
    path("admin/", admin.site.urls),

    # home page
    path("", home, name = "home"),

    # apps
    path("accounts/", include("accounts.urls")),
    path("applications/", include("applications.urls")),
    path("dashboard/", include("dashboard.urls")),
]
