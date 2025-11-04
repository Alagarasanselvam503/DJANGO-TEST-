from django.shortcuts import render,HttpResponse


# Create your views here.

def get_input(request):
    print(request.method)
    if request.method =='POST':
        name = request.POST.get("name")
        email = request.POST.get("email")
        age = request.POST.get("age")
        city = request.POST.get("city")
        return render(request,'index.html',{'name':name,'email':email,'age':age,'city':city})    
    return render(request,"index.html")

