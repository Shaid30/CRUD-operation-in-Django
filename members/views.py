from django.shortcuts import render,redirect
from .models import Member

def index(request):
    members = Member.objects.all()
    return render(request, 'index.html',{'members':members})

def add(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        Member.objects.create(name=name, email=email)
        return redirect('/')
    return render(request, 'add.html')

def edit(request,id):
    member = Member.objects.get(id=id)
    if request.method == 'POST':
        member.name = request.POST['name']
        member.email = request.POST['email']
        member.save()
        return redirect('/')
    return render(request,'edit.html', {'member': member})

def delete(request,id):
    member = Member.objects.get(id=id)
    member.delete()
    return redirect('/')


    

# Create your views here.
