"""
URL configuration for medicalPr project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from pharma import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.PurchaseDetails, name = 'home'),
    path('AddCustomer',views.AddCustomer, name='AddCustomer'),
    path('CustomerDetails',views.CustomerDetails, name='CustomerDetails'),
    path('AddDealer',views.AddDealer, name='AddDealer'),
    path('DealerDetails',views.DealerDetails, name='dealerDetails'),
    path('AddMedicine',views.AddMedicine, name='AddMedicine'),
    path('MedicineDetails',views.MedicineDetails, name='MedicineDetails'),
    path('AddEmploye',views.AddEmploye, name='AddEmploye'),
    path('EmployeDetails',views.EmployeDetails, name='EmployeDetails'),
    path('EmployeDetails/employUpdate',views.EmployeUpdate,name='EmployeUpdate'),
    path('AddPurchaseDetail',views.AddPurchaseDetail,name='AddPurchaseDetail'),
    path('PurchaseDetails',views.PurchaseDetails, name='PurchaseDetails'),
    path('DealerDetails/dealerUpdate',views.DealerUpdate,name='DealerUpdate'),
    path('AddMedicine/medicineUpdate',views.MedicineUpdate,name='MedicineUpdate'),
    path('CustomerDetails/customerUpdate',views.CustomerUpdate,name='CustomerUpdate'),
    path('Login',views.Login,name='Login'),
    path('Logout',views.Logout,name='Logout'),
    path('SignIn',views.SignIn,name='SignIn'),
    path('Medicines',views.Medicines,name='Medicines'),
    path('Medicines/PurchaseMedicine',views.PurchaseMedicine,name='PurchaseMedicine'),
    path('Orders',views.Orders,name='Orders'),
]