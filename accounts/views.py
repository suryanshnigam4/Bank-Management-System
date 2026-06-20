import random 
from django.shortcuts import render , redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from django.http import HttpResponse
from .models import BankAccount
from .forms import BankAccountForm
from .models import Transaction 
from .forms import DepositForm
from .forms import WithdrawForm
from django.contrib.auth.decorators import login_required
from .forms import TransferForm
def home(request):
    return render(request, 'accounts/home.html')
def register(request):
    if request.method =="POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            return redirect('home')
        
    else:
        form = RegisterForm()  

    return render(request, 'accounts/register.html',{'form':form})
def user_login(request):
    if request.method == 'POST':
        form =AuthenticationForm(request,data=request.POST)

        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request,'accounts/login.html',{'form': form}) 

@login_required
def dashboard(request):

    account = BankAccount.objects.filter(
        user=request.user
    ).first()

    transactions = []

    if account:
        transactions = Transaction.objects.filter(
            account=account
        ).order_by('-timestamp')

    return render(
        request,
        'accounts/dashboard.html',
        {
            'account': account,
            'transactions': transactions
        }
    )

def user_logout(request):
    logout(request) 
    return redirect('home')    
@login_required
def create_account(request):
    existing_account = BankAccount.objects.filter(
    user=request.user
    ).exists()

    if existing_account:
        return redirect('dashboard')

    if request.method == "POST":

        form = BankAccountForm(request.POST)

        if form.is_valid():

            account = form.save(commit=False)

            account.user = request.user

            account.account_number = (
                "ACC" + str(random.randint(100000, 999999))
            )

            account.save()

            return redirect('dashboard')

    else:

        form = BankAccountForm()

    return render(
        request,
        'accounts/create_account.html',
        {'form': form}
    )
@login_required
def deposit(request):

    account = BankAccount.objects.get(
        user=request.user
    )

    if request.method == "POST":

        form = DepositForm(request.POST)

        if form.is_valid():

            amount = form.cleaned_data['amount']

            account.balance += amount

            account.save()

            Transaction.objects.create(
                account=account,
                transaction_type='Deposit',
                amount=amount
            )

            return redirect('dashboard')

    else:

        form = DepositForm()

    return render(
        request,
        'accounts/deposit.html',
        {'form': form}
    )
@login_required
def withdraw(request):

    account = BankAccount.objects.get(
        user=request.user
    )

    if request.method == "POST":

        form = WithdrawForm(request.POST)

        if form.is_valid():

            amount = form.cleaned_data['amount']

            if amount > account.balance:

                return render(
                    request,
                    'accounts/withdraw.html',
                    {
                        'form': form,
                        'error': 'Insufficient Balance'
                    }
                )

            account.balance -= amount

            account.save()

            Transaction.objects.create(
                account=account,
                transaction_type='Withdraw',
                amount=amount
            )

            return redirect('dashboard')

    else:

        form = WithdrawForm()

    return render(
        request,
        'accounts/withdraw.html',
        {'form': form}
    )

@login_required
def transfer_money(request):

    sender_account = BankAccount.objects.get(
        user=request.user
    )

    if request.method == "POST":

        form = TransferForm(request.POST)

        if form.is_valid():

            receiver_acc_no = form.cleaned_data[
                'receiver_account'
            ]

            amount = form.cleaned_data['amount']

            try:

                receiver_account = BankAccount.objects.get(
                    account_number=receiver_acc_no
                )

            except BankAccount.DoesNotExist:

                return render(
                    request,
                    'accounts/transfer.html',
                    {
                        'form': form,
                        'error': 'Receiver account not found'
                    }
                )

            if receiver_account == sender_account:

                return render(
                    request,
                    'accounts/transfer.html',
                    {
                        'form': form,
                        'error': 'Cannot transfer to your own account'
                    }
                )

            if amount > sender_account.balance:

                return render(
                    request,
                    'accounts/transfer.html',
                    {
                        'form': form,
                        'error': 'Insufficient balance'
                    }
                )

            sender_account.balance -= amount
            receiver_account.balance += amount

            sender_account.save()
            receiver_account.save()

            Transaction.objects.create(
                account=sender_account,
                transaction_type='Transfer',
                amount=amount
            )

            return redirect('dashboard')

    else:

        form = TransferForm()

    return render(
        request,
        'accounts/transfer.html',
        {'form': form}
    )
@login_required
def transactions(request):

    account = BankAccount.objects.get(user=request.user)

    transactions = Transaction.objects.filter(
        account=account
    ).order_by('-timestamp')

    return render(
        request,
        'accounts/transactions.html',
        {'transactions': transactions}
    )

# Create your views here.
