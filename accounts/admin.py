from django.contrib import admin
from .models import BankAccount
from .models import Transaction
admin.site.register(Transaction)
admin.site.register(BankAccount)

# Register your models here.
