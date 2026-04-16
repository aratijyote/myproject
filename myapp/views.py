from django.shortcuts import render
def home(request):
    return render(request,'header1/home.html')
def contactus(request):
    return render(request,'header1/contactus.html')
def aboutus(request):
    return render(request,'header1/about.html')
