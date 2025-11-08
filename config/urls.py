from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('app1/', include('app1.urls')),  # app1/urls.py ga ulanish
    path('app2/', include('app2.urls')),
    path('app3/', include('app3.urls')),
]

