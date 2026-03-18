from django.shortcuts import render

# Create your views here.
def busList(request):
    return render (request,'busList.html')