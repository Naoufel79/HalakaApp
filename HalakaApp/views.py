from django.shortcuts import render
from .forms import *
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView
from .models import Contact,Degree
from django.http import HttpResponse, HttpResponseRedirect
from django.urls import reverse
from django.contrib.auth import authenticate, login, logout
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.shortcuts import render, redirect, get_object_or_404
# commet
# Create your views here.






def show(request):
    degrees = Degree.objects.all()
    return render(request,"adddegree.html",{'degrees':degrees})

def degree_update(request, id, template_name='edit.html'):

    degree= get_object_or_404(Degree, id=id )

    form = DegreeForm(request.POST or None, instance=degree)

    if form.is_valid():
        form.save()
        return redirect('/adddegree')
    return render(request, template_name, {'form':form})

def degree_create(request, template_name='insertdegree.html'):
    form = DegreeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('/adddegree')
    return render(request, template_name, {'form':form})

def update(request, id):
    degree= Degree.objects.get(id=id)
    form = DegreeForm(request.POST, instance = degree)
    if form.is_valid():
        form.save()
        return redirect("/adddegree")
    return render(request, 'edit.html', {'degree': degree})
def destroy(request, id):
    degrees = Degree.objects.get(id=id)
    degrees.delete()
    return HttpResponseRedirect('/adddegreere')




def base(request):
    return render(request, 'base2.html')

def register(request):
        registered = False

        if request.method == 'POST':
            form = StudentsForm(request.POST, request.FILES)
            if form.is_valid():
                Students = form.save(commit=False)
                Students.save()
                registered = True
            else:
                print(form.errors)
        else:
            form = StudentsForm()
        return render(request, 'registration.html', {'form': form,'registered':registered,})

def mydegrees(request):
    try:
        Mydegrees=  Degree.objects.filter(stud_id__author=request.user)

    except Degree.DoesNotExist:
        raise Http404("Poll does not exist")

    return render(request, 'mydegrees.html', {'mydegrees': Mydegrees})

def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username, password=password)
        if user:
            if user.is_active:
                login(request,user)
                return HttpResponseRedirect(reverse('base'))
            else:
                return HttpResponse("ACCOUNT IS DEACTIVATED")
        else:
            return HttpResponse("Please use correct id and password")
            # return HttpResponseRedirect(reverse('register'))
    else:
        return render(request, 'login.html' )

def login_user(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            if user.is_active:
                login(request, user)
                return HttpResponseRedirect(reverse('base'))
            else:
                return HttpResponse("ACCOUNT IS DEACTIVATED")
        else:
               return HttpResponse("Please use correct id and password")
            # return HttpResponseRedirect(reverse('register'))
    else:
        return render(request, 'login.html',{'title': 'تسجيل الدخول', })

def logout_user(request):
    logout(request)
    return render(request, 'logout.html', {
        'title': 'تسجيل الخروج'
    })
class ContactView(CreateView):
    model = Contact
    fields = '__all__'
    template_name = 'contact.html'