from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'contact', 'date_registered')
    list_filter = ('gender', 'date_registered')
    search_fields = ('name', 'contact', 'address')
    readonly_fields = ('date_registered',)
    ordering = ('-date_registered',)
    
    fieldsets = (
        ('Personal Information', {
            'fields': ('name', 'age', 'gender')
        }),
        ('Contact Information', {
            'fields': ('address', 'contact')
        }),
        ('System Information', {
            'fields': ('date_registered',),
            'classes': ('collapse',)
        }),
    ) 