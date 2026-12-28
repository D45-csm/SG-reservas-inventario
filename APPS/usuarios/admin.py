from django.contrib import admin
from .models import Usuario
from django.contrib.auth.admin import UserAdmin
# Register your models here.
@admin.register(Usuario)
class CustomerUser(UserAdmin):
    model= Usuario
    #para editar los campos
    fieldsets = UserAdmin.fieldsets + (
        ('campos importantes', {'fields': ('telefono',)}),
    )
    #para crear con los campos
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('campos importantes', {'fields': ('telefono',)}),
    )