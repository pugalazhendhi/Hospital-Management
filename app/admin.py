from django.contrib import admin

from app.models import Appointment, Department, Doctor

# Register your models here.

admin.site.register(Department)
admin.site.register(Doctor)
admin.site.register(Appointment)
