from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.welcome, name='welcome'),       # صفحة الترحيب
    path('home/', views.home, name='home'),
      # الصفحة الرئيسية بعد تسجيل الدخول

    # Auth
    path('accounts/login/', auth_views.LoginView.as_view(template_name='musabapp/login.html'), name='login'),
    path('login/', views.login_page, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_user, name='logout'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('services/', views.services, name='services'),
    path('appointment/', views.appointment, name='appointment'),
    path('home/', views.home, name='home'),
    path('loan/', views.loan, name='loan'),
    path('open-account/', views.open_account, name='open_account'),
path('credit_offer/', views.credit_offer, name='credit_offer'),
path('investment/', views.investment_view, name='investment'),
path('transactions/', views.transactions_view, name='transactions'),
path('chat/', views.chat, name='chat'),
path('schedule/', views.schedule, name='schedule'),
 path('about/', views.about, name='about'),
 path('products/', views.products, name='products'),
  path('cards/', views.cards, name='cards'),
  path('bill_pay/', views.bill_pay, name='bill_pay'),
  path('support/', views.bill_pay, name='support'),
   path('chat/', views.chat_view, name='chat'),
   path('digital/', views.digital, name='digital'),

   path('checking/', views.checking, name='checking'),
    path('savings/', views.savings, name='savings'),
    path('travel-card/', views.travel_card, name='travel_card'),
    path('history/', views.full_history, name='full_history'),
    path('annual-report-2024/', views.annual_report_2024, name='annual_report_2024'),


    # Account
    path('account/', views.account, name='account'),

    # Banking operations
    path('deposit/', views.deposit, name='deposit'),
    path('withdraw/', views.withdraw, name='withdraw'),
    path('transfer/', views.transfer, name='transfer'),
   path('security/', views.security_settings, name='security_settings'),
    path('careers/', views.careers, name='careers'),



     path(
        'logout/',
        auth_views.LogoutView.as_view(
            template_name='musabapp/logout.html'
        ),
        name='logout'
    ),
]

 