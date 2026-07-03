from django.contrib import messages

from django.shortcuts import redirect, render

from app.models import Appointment, Department, Doctor

# Create your views here.

def index(request):
    return render (request, 'index.html')

def about(request):
    return render (request, 'about.html')

def departments(request):
    return render (request, 'departments.html')

def contact(request):
    return render (request, 'contact.html')

def departmentDetails(request):
    return render (request, 'department-details.html')

def doctor(request):
    doctors = Doctor.objects.filter(status=True)
    context = {'doctors': doctors}
    return render (request, 'doctors.html', context)

def serviceDetails(request):
    return render (request, 'service-details.html')

def services(request):
    return render (request, 'services.html')

def testimonials(request):
    return render (request, 'testimonials.html')

def appointment(request):
    
    departments = Department.objects.filter(status=True)
    doctors = Doctor.objects.filter(status=True)

    if request.method == "POST":

        try:
            Appointment.objects.create(
                patient_name=request.POST.get("name"),
                email=request.POST.get("email"),
                contact=request.POST.get("phone"),
                appointment_date=request.POST.get("date"),
                department_id=request.POST.get("department"),
                doctor_id=request.POST.get("doctor"),
                description=request.POST.get("message")
            )

            messages.success(
                request,
                "Appointment booked successfully!"
            )
            
            return redirect('/')

        except Exception as e:
            messages.error(request, str(e))
            

    return render(
        request, "appointment.html",
        {
            "departments": departments,
            "doctors": doctors
        }
    )

