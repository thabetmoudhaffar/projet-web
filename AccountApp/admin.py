from django.contrib import admin
from .models import Patient, User , Doctor, Specialty
from django.contrib.auth.admin import UserAdmin
from AppointmentApp.admin import AppointmentInline

class SpecialityAdmin(admin.ModelAdmin):
    list_display=('id','name')
    search_fields = ('name',)
    list_filter=('name',)
    list_per_page = 5

class PatientAdmin(UserAdmin):
    list_display=('id','username','email','cin','phone','date_of_birth')
    search_fields = ('username','email','cin','phone','first_name','last_name')
    list_filter=('date_of_birth',)
    list_per_page = 5
    ordering = ('id',)
    inlines = [AppointmentInline]
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Patient', {'fields': ('first_name', 'last_name', 'email', 'cin', 'phone', 'date_of_birth')}),
    )
    fieldsets = (
    (None, {'fields': ('username' , 'password')}),
    ('personal info' , {'fields' : ('first_name' , 'last_name' ,  'email' , 'cin','phone','date_of_birth')}),
    ('Permissions' , {'fields': ('is_active', )}),
    ('Important dates', {'fields': ('last_login','date_joined')}),
)
    
class DoctoresAdmin(UserAdmin):
    list_display = (
        'id', 'username', 'email',
        'license_number', 'phone'
    )

    search_fields = (
        'username', 'email',
        'license_number', 'phone',
        'first_name', 'last_name'
    )

    list_per_page = 5
    ordering = ('id',)
    list_filter = ('specialities',)
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Médecin', {'fields': ('first_name', 'last_name', 'email',
                                'license_number', 'phone', 'specialities')}),
    )

    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        ('Personal info', {
            'fields': (
                'first_name', 'last_name', 'email',
                'license_number', 'phone', 'specialities'
            )
        }),
        ('Permissions', {'fields': ('is_active',)}),
        ('Important dates', {
            'fields': ('last_login', 'date_joined')
        }),
    )




class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Informations personnelles', {'fields': ('first_name', 'last_name', 'email')}),
    )


# Register your models here.
admin.site.register(Patient, PatientAdmin)
admin.site.register(User, CustomUserAdmin)
admin.site.register(Doctor, DoctoresAdmin)
admin.site.register(Specialty, SpecialityAdmin)
