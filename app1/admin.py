from django.contrib import admin
from .models import OTM, Guruh, Student


@admin.register(OTM)
class OTMAdmin(admin.ModelAdmin):
    list_display = ("title", "email", "phone", "address", "created_at")
    search_fields = ("title", "email")


@admin.register(Guruh)
class GuruhAdmin(admin.ModelAdmin):
    list_display = ("name", "yonalish", "otm", "created_at")
    search_fields = ("name", "yonalish")
    list_filter = ("otm",)


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("name", "surname", "email", "phone", "birthday", "guruh")
    search_fields = ("name", "surname", "email")
    list_filter = ("guruh",)
