from django.contrib import admin
from .models import Doctor, Appointment

# Inga namma models-a register panrom
admin.site.register(Doctor)
admin.site.register(Appointment)