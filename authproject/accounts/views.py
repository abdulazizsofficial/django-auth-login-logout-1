from django.shortcuts import render,redirect
from .models import *
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

@login_required
def homepage(request):
    return render(request,'home.html')

def signuppage(request):
    if request.method=='POST':
        Username=request.POST.get('username')
        email=request.POST.get('email')
        city=request.POST.get('city')
        Password=request.POST.get('password')
        confirm_password=request.POST.get('confirm_password')

        if Password==confirm_password:

            CustomUser.objects.create_user(
                username=Username,
                email=email,
                city=city,
                password=confirm_password,
            )
            return redirect('login')
    return render(request,'signuppage.html')

def loginpage(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)

        if user:
            login(request,user)
            return redirect('home')

    return render(request,'loginpage.html')



def logoutpage(request):
    logout(request)

    return redirect('login')