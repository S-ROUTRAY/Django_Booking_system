from django.shortcuts import render

# Create your views here.
def trainList(request):
    return render (request,'trainList.html')