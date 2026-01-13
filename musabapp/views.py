from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from decimal import Decimal

from .models import Account, Transaction
from .forms import WithdrawForm, DepositForm, TransferForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from .forms import SignUpForm
from django.contrib.auth.forms import UserCreationForm

# --------------------------
# WELCOME PAGE
# --------------------------
def welcome(request):
    return render(request, 'musabapp/welcome.html')


# --------------------------
# LOGIN PAGE
# --------------------------
def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')

    form = AuthenticationForm()

    if request.method == "POST":
        form = AuthenticationForm(data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, 'musabapp/login.html', {"form": form})


# --------------------------
# LOGOUT
# --------------------------
def logout_user(request):
    logout(request)
    return redirect('login')


# --------------------------
# HOME PAGE
# --------------------------
@login_required(login_url='login')  # أي شخص غير مسجل دخول يُحوّل على login page فقط
def home(request):
    account, _ = Account.objects.get_or_create(user=request.user)
    transactions = account.transactions.all().order_by('-timestamp')[:10]

    return render(request, 'musabapp/home.html', {
        'account': account,
        'transactions': transactions
    })


# --------------------------
# ACCOUNT PAGE
# --------------------------
@login_required
def account(request):
    """User profile page"""
    account, _ = Account.objects.get_or_create(user=request.user)
    return render(request, 'musabapp/account.html', {"account": account})


# --------------------------
# WITHDRAW
# --------------------------
@login_required
def withdraw(request):
    account = Account.objects.get(user=request.user)

    if request.method == 'POST':
        form = WithdrawForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']

            if account.balance >= amount:
                account.balance -= Decimal(amount)
                account.save()

                Transaction.objects.create(
                    account=account,
                    tx_type=Transaction.WITHDRAW,
                    amount=amount
                )

                messages.success(request, "Withdrawal successful.")
                return redirect('home')
            else:
                messages.error(request, "Insufficient balance.")
    else:
        form = WithdrawForm()

    return render(request, 'musabapp/withdraw.html', {"form": form, "account": account})


# --------------------------
# DEPOSIT
# --------------------------
@login_required
def deposit(request):
    account = Account.objects.get(user=request.user)

    if request.method == 'POST':
        form = DepositForm(request.POST)
        if form.is_valid():
            amount = form.cleaned_data['amount']

            account.balance += Decimal(amount)
            account.save()

            Transaction.objects.create(
                account=account,
                tx_type=Transaction.DEPOSIT,
                amount=amount
            )

            messages.success(request, "Deposit successful.")
            return redirect('home')
    else:
        form = DepositForm()

    return render(request, 'musabapp/deposit.html', {"form": form, "account": account})


# --------------------------
# TRANSFER
# --------------------------
@login_required
def transfer(request):
    account = Account.objects.get(user=request.user)

    if request.method == 'POST':
        form = TransferForm(request.POST)

        if form.is_valid():
            to_iban = form.cleaned_data['to_iban']
            amount = form.cleaned_data['amount']

            # التحقق من وجود حساب المستقبل
            try:
                to_account = Account.objects.get(iban=to_iban)
            except Account.DoesNotExist:
                messages.error(request, "Receiver account not found.")
                return redirect('transfer')

            # التحقق من رصيد المرسل
            if account.balance >= amount:
                account.balance -= Decimal(amount)
                to_account.balance += Decimal(amount)

                account.save()
                to_account.save()

                Transaction.objects.create(
                    account=account,
                    tx_type=Transaction.TRANSFER,
                    amount=amount,
                    to_account=to_account
                )

                messages.success(request, "Transfer completed.")
                return redirect('home')
            else:
                messages.error(request, "Insufficient balance.")
    else:
        form = TransferForm()

    return render(request, 'musabapp/transfer.html', {"form": form, "account": account})


# --------------------------
# REGISTER (UserCreationForm)
# --------------------------
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, "Account created successfully. You can now log in.")
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'musabapp/register.html', {'form': form})


# --------------------------
# SIGNUP (SignUpForm)
# --------------------------
def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # يسجل الدخول مباشرة بعد التسجيل
            return redirect('home')  # أو أي صفحة تريدين
    else:
        form = SignUpForm()
    return render(request, 'musabapp/signup.html', {'form': form})


def contact(request):
    if request.method == "POST":
        # لو حبيتي، ممكن هنا تعملي منطق إرسال الرسالة بالبريد أو تخزينها
        name = request.POST.get("name")
        email = request.POST.get("email")
        subject = request.POST.get("subject")
        message = request.POST.get("message")
        print(f"Message from {name}: {subject} - {message} ({email})")
        # ممكن تضيفي رسالة نجاح في الصفحة
    return render(request, "musabapp/contact.html")


def services(request):
    return render(request, "musabapp/services.html")
def appointment(request):
    return render(request, "musabapp/appointment.html")

def loan(request):
    return render(request, "musabapp/loan.html")

def open_account(request):
    return render(request, "musabapp/open_account.html")
# views.py
from django.shortcuts import render

def credit_offer_view(request):
    return render(request, 'credit_offer.html')


def investment_view(request):
    # سترجع صفحة investment.html
        return render(request, 'musabapp/investment.html')



@login_required(login_url='login')  # ← هنا تحمي الصفحة
def transactions_view(request):
    account = request.user.account
    transactions = account.transactions.all().order_by('-timestamp')
    return render(request, 'musabapp/transactions.html', {
        'account': account,
        'transactions': transactions
            })


@login_required(login_url='login')
def my_account_view(request):
    account = request.user.account
    transactions = account.transactions.all().order_by('-timestamp')
    return render(request, 'musabapp/my_account.html', {
        'account': account,
        'transactions': transactions
    })

def chat(request):
    return render(request, 'musabapp/chat.html')
 
def schedule(request):
    return render(request, 'musabapp/schedule.html')
def about(request):
    return render(request, 'musabapp/about.html')

def products(request):
    return render(request, 'musabapp/products.html')


def cards(request):
    return render(request, 'musabapp/cards.html')


def bill_pay(request):
    return render(request, 'musabapp/bill_pay.html')

def support(request):
    return render(request, 'musabapp/support.html')


def chat_view(request):
    context = {}
    if request.user.is_authenticated:
        try:
            context['account'] = Account.objects.get(user=request.user)
        except Account.DoesNotExist:
            context['account'] = None
    return render(request, 'musabapp/chat.html', context)

def credit_offer(request):
    return render(request, 'musabapp/credit_offer.html')

def digital(request):
    return render(request, 'musabapp/digital.html')

def checking(request):
    return render(request, 'musabapp/checking.html')

def savings(request):
    return render(request, 'musabapp/savings.html')

def travel_card(request):
    return render(request, 'musabapp/travel_card.html')

def security_settings(request):
    return render(request, 'musabapp/security_settings.html')

def full_history(request):
    return render(request, 'musabapp/full_history.html')

def annual_report_2024(request):
    return render(request, 'musabapp/annual_report_2024.html')

def careers(request):
    return render(request, 'musabapp/careers.html')


