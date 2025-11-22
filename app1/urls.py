from django.contrib import admin
from django.urls import path
from app1 import views

urlpatterns = [
    path("admin/", admin.site.urls),

    path("otm/", views.otm_list, name="otm_list"),
    path("otm/add/", views.otm_create, name="otm_add"),
    path("otm/update/<int:pk>/", views.otm_update, name="otm_update"),
    path("otm/delete/<int:pk>/", views.otm_delete, name="otm_delete"),

    path("guruh/", views.guruh_list, name="guruh_list"),
    path("guruh/add/", views.guruh_create, name="guruh_add"),
    path("guruh/update/<int:pk>/", views.guruh_update, name="guruh_update"),
    path("guruh/delete/<int:pk>/", views.guruh_delete, name="guruh_delete"),

    path("student/", views.student_list, name="student_list"),
    path("student/add/", views.student_create, name="student_add"),
    path("student/update/<int:pk>/", views.student_update, name="student_update"),
    path("student/delete/<int:pk>/", views.student_delete, name="student_delete"),
]
