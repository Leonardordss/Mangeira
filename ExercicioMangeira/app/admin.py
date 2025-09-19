from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# Register your models here.
from .models import * #após montar a tabela no Models é necessário acrescentar aqui para migrar para o site

class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ['id','email', 'cpf']
    search_fields = ['email', 'cpf',]
    ordering = ['email']

admin.site.register(CustomUser, CustomUserAdmin)
admin.site.register(Product)
admin.site.register(Piece)
admin.site.register(Request)
admin.site.register(CreditCardInfo)

