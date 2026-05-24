from django.contrib import admin
from django.urls import path
from events.views import register_event

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', register_event),  # show form at homepage
]
