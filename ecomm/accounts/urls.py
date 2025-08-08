
from django.urls import path
from .views import *

urlpatterns = [
    path('login/',login_page,name='login'),
    path('register/',register_page,name='register'),
    path('activate_email/<email_token>/',activate_email,name='activate_email'),
    path('cart/',cart,name='cart'),
    path('<uid>/',add_to_cart,name='add_to_cart'),
    path('remove_item/<uid>/',remove_item,name='remove_item')

]