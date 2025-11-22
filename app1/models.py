from django.db import models


class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class OTM(BaseModel):
    title = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=255)

    def __str__(self):
        return self.title


class Guruh(BaseModel):
    name = models.CharField(max_length=200)
    yonalish = models.CharField(max_length=200)
    otm = models.ForeignKey(OTM, on_delete=models.CASCADE, related_name="guruhlar")

    def __str__(self):
        return self.name


class Student(BaseModel):
    name = models.CharField(max_length=150)
    surname = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    birthday = models.DateField()
    guruh = models.ForeignKey(Guruh, null=True, blank=True, on_delete=models.SET_NULL, related_name="studentlar")

    def __str__(self):
        return f"{self.name} {self.surname}"
