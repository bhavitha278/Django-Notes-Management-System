from django.shortcuts import render,redirect
from django.http import HttpResponse
from city.models import students
from django.contrib import messages

# Create your views here.
def home(request):
    return HttpResponse('this is my app view')

def trophy(request):
    return HttpResponse('2025,2026')

def team(request):
    return HttpResponse('this is my view')

def city(request):
    return HttpResponse('tokyo')

def jersey(request):
    return HttpResponse('18')

def home(request):
    return render(request,'home.html')
def about(request):
    return render(request,'about.html')
def contact(request):
    return render(request,'contact.html')
def project(request):
    return render(request,'project.html')
def service(request):
    return render(request,'service.html')
def navbar(request):
    return render(request,'navbar.html')
def footer(request):
    return render(request,'footer.html')



def add(request):
    obj=students(stu_id=104,name='anu',email='anu@gmail.com',phone_nu=1234567899,dept='cse')
    obj.save()
    return HttpResponse('one record is inserted')
def multi(request):
    stu=[
        students(stu_id=105,name='harini',email='harini@gmail.com',phone_nu=100000000000,dept='csd'),
        students(stu_id=106,name='harini',email='anu@gmail.com',phone_nu=1234567899,dept='cse'),
        students(stu_id=107,name='harini',email='anu@gmail.com',phone_nu=1234567899,dept='cse'),
        students(stu_id=108,name='harini',email='anu@gmail.com',phone_nu=1234567899,dept='cse'),
        students(stu_id=109,name='harini',email='anu@gmail.com',phone_nu=1234567899,dept='cse'),
        students(stu_id=110,name='harini',email='anu@gmail.com',phone_nu=1234567899,dept='cse')
    ]
    students.objects.bulk_create(stu)
    return HttpResponse('multiple.....')
def display(request):
    obj=students.objects.values()
    return HttpResponse(obj)
def get_id(request):
    obj=students.objects.get(stu_id=105)
    return HttpResponse(f'{obj.stu_id},{obj.name},{obj.email},{obj.phone_nu}')
def filter_id(request):
    obj=students.objects.filter(name='harini')
    return HttpResponse(obj.values())
def update_id(request):
    obj=students.objects.get(stu_id=104)
    obj.name='vinitha'
    obj.email='vinitha@gmail.com'
    obj.phone_nu=2222226789
    obj.save()
    return HttpResponse('one record is updated')
def delete_id(request):
    obj=students.objects.get(stu_id=110)
    obj.delete()
    return HttpResponse('one record is deleted')
def get_record(request):
    obj=students.objects.get(stu_id=104)
    return render(request,'get_id.html',{'obj1':obj})
def get_record(request,aa):
    try:
       obj=students.objects.get(stu_id=aa)
       return render(request,'get_id.html',{'obj1':obj})
    except:
       return HttpResponse('record is not found')
def multi(request):
    obj=students.objects.all()
    return render(request,'multi.html',{'obj1':obj})
def insert_record(request):
    if request.method=='POST':
        stu_id=request.POST.get('stu_id')
        name=request.POST.get('name')
        email=request.POST.get('email')
        phone_nu=request.POST.get('phone_nu')
        students.objects.create(
            stu_id=stu_id,
            name=name,
            email=email,
            phone_nu=phone_nu
        )
        messages.success(request,'record inserted successfully')
        return redirect('multi')
    return render(request,'form.html')
def update_record(request,id):
  try:
      obj=students.objects.get(stu_id=id)
      if request.method=='POST':
        obj.stu_id=request.POST.get('stu_id')
        obj.name=request.POST.get('name')
        obj.email=request.POST.get('email')
        obj.phone_nu=request.POST.get('phone_nu')
        obj.save()
        messages.success(request,'update successfully')
        return redirect('multi')
      return render(request,'update.html',{'obj1':obj})
  except:
        messages.error(request,'record not updated')
        return redirect('multi')
def delete_record(request,id):
  try:
      obj=students.objects.get(stu_id=id)
      obj.delete()
      return redirect('multi')
  except:
      return HttpResponse('record not deleted')






        





