from django.contrib import admin
from django.urls import path,include

from . import views
urlpatterns = [

    path('',views.products_listing),
    path('sale/',views.new_sale),
    path('tshirts/',views.tshirts),
    path('watches/',views.watches),
    path('shoes/',views.shoes),
]

