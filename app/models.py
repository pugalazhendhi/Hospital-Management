from datetime import datetime
import os
from django.db import models

# python -m pip install Pillow
def get_file_name(instance, filename):
    now_time = datetime.now().strftime("%Y%m%d%H%M%S")
    filename = f"{now_time}_{filename}"
    return os.path.join("doctorIMG", filename)


# ==========================
# Department Model
# ==========================
class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "departments"
        ordering = ["name"]

    def __str__(self):
        return self.name


# ==========================
# Doctor Model
# ==========================
class Doctor(models.Model):
    doctor_name = models.CharField(max_length=100)

    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="doctors"
    )

    specialist = models.CharField(max_length=100)
    experience = models.PositiveIntegerField(
        help_text="Experience in Years"
    )

    description = models.TextField()

    image = models.ImageField(
        upload_to=get_file_name,
        null=True,
        blank=True
    )

    status = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "doctors"
        ordering = ["doctor_name"]

    def __str__(self):
        return f"{self.doctor_name} ({self.department.name})"


# ==========================
# Appointment Model
# ==========================
class Appointment(models.Model):

    STATUS_CHOICES = (
        ("Pending", "Pending"),
        ("Confirmed", "Confirmed"),
        ("Completed", "Completed"),
        ("Cancelled", "Cancelled"),
    )

    patient_name = models.CharField(max_length=100)

    email = models.EmailField()

    contact = models.CharField(max_length=15)

    appointment_date = models.DateField()

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name="appointments"
    )
    
    department = models.ForeignKey(
        Department,
        on_delete=models.PROTECT,
        related_name="appointments"
    )

    description = models.TextField(max_length=500)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "appointments"
        ordering = ["-created_at"]

        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date", "contact"],
                name="unique_doctor_appointment"
            )
        ]

    def __str__(self):
        return f"{self.patient_name} - {self.doctor.doctor_name}"