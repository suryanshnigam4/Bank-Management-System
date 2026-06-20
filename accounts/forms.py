from django import forms
from django.contrib.auth.models import User
from .models import BankAccount
 
class RegisterForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:
        model = User
        fields = ['username','email','password']

class BankAccountForm(forms.ModelForm):
    class Meta :
        model = BankAccount
        fields = ['account_type']

class DepositForm(forms.Form):
    amount = forms.DecimalField(max_digits=12, decimal_places=2)

class WithdrawForm(forms.Form):
    amount = forms.DecimalField(max_digits=12,decimal_places=2)
class TransferForm(forms.Form):
    receiver_account = forms.CharField(max_length=20)
    amount = forms.DecimalField(max_digits=12, decimal_places=2)            