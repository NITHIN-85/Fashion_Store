# how to create a views in Django
#(8/12/2026)
from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')

#we can create the multiple pages 

def products(request):
    return render(request, 'products.html')

def orders(request):
    return render(request, 'orders.html')


def profile(request):
    return render(request,'profile.html')






































# #(9/12/2026)
# #connecting the templates(like html files) to the views file
# from django.http import HttpResponse
# from django.shortcuts import render

# def home(request):
#     return render(request, 'index.html')

# def products(request):
#     return render(request, 'products.html')
# def orders(request):
#     return render(request, 'orders.html')
