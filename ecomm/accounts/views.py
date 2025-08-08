from django.shortcuts import render,redirect,HttpResponse
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from .models import Profile,Cart,CartItems
from products.models import Product,SizeVariant
# Create your views here.
def login_page(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        print(email)

        user_obj=User.objects.filter(username=email)
        
        if not user_obj.exists():
            messages.warning(request,'Email does not exist')
            return redirect('login')
        if not user_obj[0].profile.is_email_verified:
            messages.warning(request,'Email is not verified')
            return redirect('login')

        user_obj=authenticate(username=email,password=password)
        if user_obj:
            login(request,user_obj)
            messages.success(request,'Login success')
            return redirect('/')
        
        messages.warning(request,'Invalid Credentials')
        return redirect('register')
    return render(request,'accounts/login.html')


def register_page(request):
    if request.method=='POST':
        first_name=request.POST.get('first_name')
        last_name=request.POST.get('last_name')
        email=request.POST.get('email')
        password=request.POST.get('password')

        user_obj=User.objects.filter(username=email)
        if user_obj.exists():
            messages.warning(request,'Email already existing')
            return redirect('register')
        
        user_obj=User.objects.create(first_name=first_name,last_name=last_name,email=email,username=email)
        user_obj.set_password(password)
        user_obj.save()
        messages.success(request,'An email has been send to your email id')
        return redirect('register')


    return render(request,'accounts/register.html')
def activate_email(request,email_token):
    print(email_token)
    try:
        user=Profile.objects.get(email_token=email_token)
        print(user.email_token)
        user.is_email_verified=True
        user.save()
        return redirect('/')
    except Exception as e:
        return HttpResponse(request,'Invalid token')
    
def add_to_cart(request,uid):
    variant=request.GET.get('variant')
    product=Product.objects.get(uid=uid)
    user=request.user
    cart,_= Cart.objects.get_or_create(user=user,is_paid=False)
    cart_item=CartItems.objects.create(cart=cart,product=product)   
    
    if variant:
        variant=request.GET.get('variant')
        print(variant)
        size_variant=SizeVariant.objects.get(size_name=variant)
        cart_item.size_variant=size_variant
        cart_item.save()
    return redirect('cart')

def cart(request):
    context={'cart':Cart.objects.get(is_paid=False,user=request.user)}

    return render(request,'accounts/cart.html',context)
def remove_item(request,uid):
    CartItems.objects.get(uid=uid).delete()
    return redirect('cart')

