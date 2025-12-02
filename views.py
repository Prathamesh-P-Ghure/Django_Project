from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import *
# Create your views here.
def checking(request):
    return HttpResponse('Hari Om Bapu')

def home_pg_working(request):
    obj = loader.get_template('home.html')
    return HttpResponse(obj.render())

def learning_pg_working(request):
    obj1 = loader.get_template('learning.html')
    return HttpResponse(obj1.render())

def license_pg_working(request):
    obj2 = loader.get_template('license.html')
    return HttpResponse(obj2.render())

def login_working(request):
    obj3 = loader.get_template('Login.html')
    return HttpResponse(obj3.render())

def registration_working(request):
    if request.method =='POST':
        check_form_type = request.POST.get('form_type')
        if check_form_type =='learner_registration_form':
            name = request.POST['username']
            email = request.POST['useremailid']
            mob_no = request.POST['usernumber']
            aadhar_no = request.POST['useraadharno']

            #then i have to make object of my class 
            my_obj = learners_registration(
                learner_name = name,
                learner_email = email,
                learner_mobile_no = mob_no,
                learner_aadhar_card = aadhar_no
            )
            my_obj.save()#to save changes
            return HttpResponse('Wow Saved Details')
        elif check_form_type =='trainer_registration_form':
            name = request.POST['trainer_name']
            email = request.POST['trainer_email']
            mobile_no = request.POST['trainer_no']
            aadhar_no = request.POST['trainer_aadhar']

            my_class_obj = trainers_registration(
                trainer_name = name,
                trainer_email = email,
                trainer_mobile_no = mobile_no,
                trainer_aadhar_card = aadhar_no
            )
            my_class_obj.save()
            return HttpResponse('Results saved')
        else:
            return HttpResponse('Something Went Wrong !!!')
    obj4 = loader.get_template('Registration.html')
    return HttpResponse(obj4.render({},request))
    #return render(request, 'Registration.html') //or you can write like this
