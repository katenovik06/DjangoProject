from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def index(request):
    return HttpResponse("<h1>Привет, МИР!<h1>")

def second_page(request):
    return render(request, "second_page.html")

def page1(request):
    return render(request, "1_page.html")

def page2(request):
    return render(request, "2_page.html")

def page3(request):
    return render(request, "3_page.html")

def page4(request):
    return render(request, "4_page.html")

def page5(request):
    return render(request, "5_page.html")

