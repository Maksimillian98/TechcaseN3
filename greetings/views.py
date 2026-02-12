from django.shortcuts import render
from .models import Greeting

# Create your views here.
def index(request):
    if request.method == "POST":
        name = request.POST.get("name","").strip()
        if name:
            Greeting.objects.create(name=name)
            return render(request, "greetings/index.html",{
                "name":name
            })
        else:
            return render(request, "greetings/index.html",{
                'error': 'Убедитесь, что имя было введено!'
            })

    return render(request, "greetings/index.html")