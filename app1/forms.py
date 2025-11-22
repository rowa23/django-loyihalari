from django import forms
from .models import OTM, Guruh, Student


class OTMForm(forms.ModelForm):
    class Meta:
        model = OTM
        fields = "__all__"


class GuruhForm(forms.ModelForm):
    class Meta:
        model = Guruh
        fields = "__all__"


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = "__all__"
