
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('pharmacy/', include('pharmacy.urls')),
    path('', include('patients.urls')),
    
]


# Custom Error Handlers
handler404 = 'patients.views.custom_404'
handler500 = 'patients.views.custom_500'
handler403 = 'patients.views.custom_403'
handler400 = 'patients.views.custom_400'