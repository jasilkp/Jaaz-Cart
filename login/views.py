from django.shortcuts import render

# Create your views here.
from django.contrib import messages
from django.shortcuts import render , redirect
from django.contrib.auth.models import User,auth




def login(requist):
    if requist.method=='POST':
        username=requist.POST['username']
        password=requist.POST['password']
        user=auth.authenticate(username=username,password=password)
        if user is not None:
            auth.login(requist,user)
            return redirect('/')
        else:
            messages.info(requist,'Invalid details')
            return redirect('login')
    else:
        return render(requist,'login.html')



def register(requist):
    if requist.method=="POST":
        username=requist.POST['username']
        first_name=requist.POST['first_name']
        last_name = requist.POST['last_name']
        password = requist.POST['password']
        password2=requist.POST['password2']
        email = requist.POST['email']
        if password==password2:
            if User.objects.filter(username=username).exists():
                messages.info(requist,'Username already taken')
                return redirect('register')
            elif User.objects.filter(email=email).exists():
                messages.info(requist,'Email already taken')
                return redirect('register')
            else:
                 user=User.objects.create_user(username=username,first_name=first_name,last_name=last_name,password=password,email=email)
                 user.save()
                 return redirect('/')
        else:
            messages.info(requist,'password not matched')
            return redirect('register')

    else:
         return render(requist,'Registration.html')
def logout(requist):
    auth.logout(requist)
    return redirect('/')
