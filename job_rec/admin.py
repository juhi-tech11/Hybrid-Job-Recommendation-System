from django.contrib import admin
from .models import *
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin

admin.site.register(Job)
admin.site.register(CandidateProfile)
admin.site.register(Recruiter)
admin.site.register(Application)


# 🔹 Customize User admin
class CustomUserAdmin(UserAdmin):
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(is_staff=True)   # Only show admins

admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

# Register your models here.
