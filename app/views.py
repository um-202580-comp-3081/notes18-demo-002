from django.shortcuts import render, get_object_or_404
from .models import Coffee


# Create your views here.
def coffee_list(request):
    coffees = Coffee.objects.all()
    context = {
        "coffees": coffees,
    }
    return render(request, "app/coffee_list.html", context)


def coffee_detail(request, id):
    coffee = get_object_or_404(Coffee, id=id)
    context = {
        "coffee": coffee,
    }
    return render(request, "app/coffee_detail.html", context)
