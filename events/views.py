from django.shortcuts import render,redirect
from .models import Event,Registration
from .forms import RegistrationForm

def home(request):
    events = Event.objects.all()

    return render(request, "events/home.html", {"events": events})   

def register(request, event_id):

    event = Event.objects.get(id=event_id)
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save(commit=False)
            registration.event = event
            registration.save()
            return redirect('success',registration_id=registration.id)

    else:
        form = RegistrationForm()
    
    return render(request,"events/register.html",{"form": form, "event": event})

def success(request,registration_id):
    registration = Registration.objects.get(id=registration_id)

    return render(request,"events/success.html",{"registration":registration})

def registration_detail(request,registration_id):
    registration=Registration.objects.get(id=registration_id)
    return render(request,"events/registration_detail.html",{"registration":registration})

def my_registrations(request):
    registrations = Registration.objects.all()
    return render(request,"events/my_registrations.html",{"registrations":registrations})

def cancel_registration(request,registration_id):
    registration= Registration.objects.get(id=registration_id)
    registration.delete()
    return redirect("/my-registrations/")

def event_detail(request,event_id):
    event = Event.objects.get(id=event_id)
    return render(request,"events/detail.html",{"event":event})