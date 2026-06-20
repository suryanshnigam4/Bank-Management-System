from django.db import models
from django.contrib.auth.models import User

class BankAccount(models.Model):
    ACCOUNT_TYPES = [
        ('Savings', 'Savings'),
        ('Current', 'Current'),
    ]
    user = models.ForeignKey(
        User, on_delete=models.CASCADE
    )
    account_number = models.CharField(
        max_length = 20, unique = True
    )
    account_type = models.CharField(
        max_length = 20 , choices=ACCOUNT_TYPES
    )
    balance = models.DecimalField(
        max_digits = 12,
        decimal_places = 2,
        default = 0.00
    )
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.account_number

class Transaction(models.Model):

    TRANSACTION_TYPES = [
        ('Deposit', 'Deposit'),
        ('Withdraw', 'Withdraw'),
        ('Transfer', 'Transfer'),
    ]

    account = models.ForeignKey(
        BankAccount,
        on_delete=models.CASCADE
    )

    transaction_type = models.CharField(
        max_length=20,
        choices=TRANSACTION_TYPES
    )

    amount = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    timestamp = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.transaction_type} - {self.amount}"
# Create your models here.
