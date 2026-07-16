from django.contrib import admin
from .models import Passenger, Bus, Route, Booking, Payment

admin.site.register(Passenger)
admin.site.register(Bus)
admin.site.register(Route)
admin.site.register(Booking)
admin.site.register(Payment)
