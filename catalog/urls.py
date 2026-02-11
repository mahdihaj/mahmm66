from django.urls import path
from . import views

app_name = "catalog"

urlpatterns = [
    path("", views.home, name="home"),
    path("catalog-page/", views.catalog_page, name="catalog_page"),
]
