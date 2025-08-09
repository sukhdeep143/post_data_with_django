from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.
def sayHello(req):
    return HttpResponse("Hello django server !!!!")


def home(req):
    return render(req, 'form/index.html')