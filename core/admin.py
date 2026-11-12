from django.contrib import admin
from .models import Members, Coaches, Sports, Subscriptions, Bookings

admin.site.register(Members)
admin.site.register(Coaches)
admin.site.register(Sports)
admin.site.register(Subscriptions)
admin.site.register(Bookings)