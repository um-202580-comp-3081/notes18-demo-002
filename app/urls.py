from django.urls import path
from . import views

app_name = "app"

urlpatterns = [
    path("coffees/", views.coffee_list, name="coffees"),
    path("coffees/<int:id>", views.coffee_detail, name="coffee"),
]
