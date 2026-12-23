from django.shortcuts import render
from django.http import HttpResponse
import requests
from .models import product

# Create your views here.
def products_listing(request):
    products = product.objects.all()
    data_from_db={'products':products}
    return render(request, 'products.html', data_from_db)




















#fetching the data from the API and passing it to the template using the API key 
# def products_listing(request):
#     url = "https://dummyjson.com/products/category/mens-shirts"
#     response = requests.get(url, timeout=10)
#     response.raise_for_status()
#     data = response.json()
#     # items = data["products"]
#     # items = [] 
#     # p = {'products': items}
#     return render(request, 'products.html', data)



#Accesing the using the dictionary and passing the data to the template using the dictionary list (hardcored data)
# def products_listing(request):
#     items = [
#         {
#             'title': 'White T-shirt',
#             'price': 599,
#             'rating': 4.5,
#             'description': 'Comfortable cotton white T-shirt for everyday wear.',
#             'brand': 'Puma',
#             'stock': 25
#         },
#         {
#             'title': 'Black T-shirt',
#             'price': 699,
#             'rating': 4.3,
#             'description': 'Premium black T-shirt with a stylish design.',
#             'brand': 'Nike',
#             'stock': 30
#         },
#         {
#             'title': 'Blue Denim Shirt',
#             'price': 1299,
#             'rating': 4.6,
#             'description': 'Classic blue denim shirt for a casual look.',
#             'brand': 'Levis',
#             'stock': 15
#         },
#         {
#             'title': 'Casual Sneakers',
#             'price': 1999,
#             'rating': 4.7,
#             'description': 'Lightweight and comfortable sneakers for daily use.',
#             'brand': 'Adidas',
#             'stock': 20
#         },
#         {
#             'title': 'Formal Shoes',
#             'price': 2499,
#             'rating': 4.4,
#             'description': 'Elegant formal shoes suitable for office and events.',
#             'brand': 'Woodland',
#             'stock': 12
#         },
#         {
#             'title': 'Classic Watch',
#             'price': 1599,
#             'rating': 4.5,
#             'description': 'Stylish classic watch with a premium finish.',
#             'brand': 'Fastrack',
#             'stock': 18
#         },
#         {
#             'title': 'Leather Jacket',
#             'price': 3499,
#             'rating': 4.8,
#             'description': 'Trendy leather jacket for a bold fashion statement.',
#             'brand': 'Roadster',
#             'stock': 10
#         },
#         {
#             'title': 'Slim Fit Jeans',
#             'price': 1499,
#             'rating': 4.2,
#             'description': 'Modern slim-fit jeans with a comfortable fit.',
#             'brand': 'Levis',
#             'stock': 22
#         },
#         {
#             'title': 'Smart Watch',
#             'price': 2999,
#             'rating': 4.6,
#             'description': 'Smart watch with fitness tracking features.',
#             'brand': 'Noise',
#             'stock': 14
#         }
#     ]
#     p = {'products': items}
#     return render(request, 'products.html', p)





















# using the list and passing the data to the template using context dictionary
# def products_listing(request):
#     items = ['White T-shirt',
#             'Black T-shirt',
#             'Blue Denim Shirt',
#             'Casual Sneakers',
#             'Formal Shoes',
#             'Classic Watch',
#             'Leather Jacket',
#             'Slim Fit Jeans',
#             'Smart Watch',
#     ]
#     p={'products':items}
#     return render(request, 'products.html',p)


# using the dictionary and passing the data to the template using context dictionary

# def products_listing(request):
#     context = {'p_name':'White T-shirt',
#                 'p_price':'500',
#                 'p_rating':8.6}
#     return render(request, 'products.html',context)




def new_sale(request):
    return render(request,'sales.html')

def tshirts(request):
    return render(request, 'tshirts.html')

def watches(request):
    return render(request, 'watches.html')

def shoes(request):
    return render(request, 'shoes.html')

