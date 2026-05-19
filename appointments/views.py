from django.shortcuts import render, redirect, get_object_or_404
from .models import Doctor, Appointment
from .forms import AppointmentForm


def home(request):
    return render(request, 'appointments/home.html')


def doctors(request):
    doctors_list = Doctor.objects.all()
    return render(request, 'appointments/doctors.html', {
        'doctors': doctors_list
    })


def book_appointment(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('appointments')
    else:
        form = AppointmentForm()

    return render(request, 'appointments/book.html', {
        'form': form
    })


def appointments(request):
    appointments_list = Appointment.objects.all()
    return render(request, 'appointments/appointments.html', {
        'appointments': appointments_list
    })


def cancel_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.delete()
    return redirect('appointments')