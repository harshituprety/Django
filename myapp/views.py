from django.shortcuts import render
from .models import Student
# Create your views here.

def home(req):
    # data={
    #     'name':'Rohan',
    #     'city':'Lucknow',
    #     'country':'usa',
    #     'place':'this is django class'
    # }
    return render(req, 'home.html')
def login(req):
    
    return render(req,'login.html')
def register(req):
    
    return render(req,'register.html')

def contact(req):
    
    return render(req,'contact.html')
def about(req):
    return render(req,'about.html')

# def feature(req):
    # data=[{'name':'hardik','age': 31},{'name':'kamal','age':22},{'name':'joseph','age':24}]
    # data = {'name':'Girish','age':26}
    # return render(req,'feature.html',{'xyz':data})

def reg_data(req):
    if req.method =='POST':
        print("REGISTER VIEW HIT")
        
        n=req.POST.get('name')
        e=req.POST.get('email')
        ph=req.POST.get('phone')
        cp=req.POST.get('confirm')
        p=req.POST.get('password')
        s=req.POST.get('search')
        g=req.POST.get('gender')
        q=req.POST.get('qualification')
        f=req.FILES.get('file')
        i=req.FILES.get('image')
        user=Student.objects.filter(email=e)
        if user:
            msg='Email already exists'
            return render(req,'register.html',{'msg':msg})
        else:
            if p==cp:
                Student.objects.create(name=n,
                email=e,
                phone=ph,
                password=p,
                search=s,
                gender=g,
                qualification=q,
                file=f,
                image=i
                )
                msg='Registration Successfully'
                return render(req,'login.html',{'msg':msg})
            else:
                msg='password & confirm not matched'
                return render(req,'register.html',{'msg':msg})
            
        
        