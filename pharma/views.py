from django.shortcuts import render, redirect
from django.contrib import messages

from .models import *
from .forms import *
# Create your views here.
def home(request):
    return render(request,'homePage.html')
def Orders(request):
   
    Cemail = request.session['customer_email']
    Cmobile = request.session['customer_phone']
    
    pd = purchaseDetails.objects.filter(mobile = Cmobile,email = Cemail)

    context = {
        'pd' : pd
    }
    
    return render(request,'Orders.html',context)

def PurchaseMedicine(request):
        msg = ""
        if not 'customer_email' in request.session :
            msg = "Kindly Login first!!!"
            return render(request,'login.html',{'msg':msg})
           
        if request.method == "POST":
          
          form = PurchaseForm(request.POST)
          if form.is_valid():
           form.save()
           messages.success(
                request,
                "Medicine purchased successfully!"
            )
           print("data saved ")
           return redirect("Medicines")
          else:
            print(form.errors.as_json())
        msg = "error"

        return render(request,'login.html',{'msg':msg})


def Login(request):
        
        msg =""

        if request.method == 'POST':
            email = request.POST.get('loginId')
            password = request.POST.get('password')

            try:
                form = customerManagements.objects.get(email=email,password=password)
                
                request.session['customer_email'] = form.email
                request.session['customer_fname'] = form.first_name
                request.session['customer_lname'] = form.last_name
                request.session['customer_phone'] = form.phone_number
                request.session['customer_address'] = form.address

                if email == 'admin444@gmail.com' :
                    return redirect('home')
                else :
                    return redirect('Medicines')
            
            except customerManagements.DoesNotExist:
                msg =  "Wrong credentials"



        return render(request,'Login.html',{'msg':msg})

def SignIn(request):
    if request.method == 'POST' :

        form = CustomerForm(request.POST)

        if form.is_valid():

            password = request.POST.get('password')
            cpassword = request.POST.get('cpassword')

            if password != cpassword:
                return render(request,'SignIn.html',{
                    'msg' : 'Password do not match'
                })
            form.save()
            messages.success(
                request,
                "Account created successfully"
            )
            print("Data saved")

            return redirect("Login")


    return render(request,'SignIn.html')

def Logout(request):
    request.session.flush()

    return redirect('Medicines')
def Medicines(request):
   mds = medicineDetails.objects.all()
   context = {
        'mds' : mds
    }
    
   return render(request,'medicine.html',context)
def AddCustomer(request):

    if request.method == "POST":

        form = CustomerForm(request.POST)

        if form.is_valid():

            form.save()

            print("DATA SAVED")

            return redirect('AddCustomer')

        else:

            return render(request, 'AddCustomer.html', {
                'form': form
            })

    else:

        form = CustomerForm()

    return render(request, 'AddCustomer.html', {
        'form': form
    })

def CustomerUpdate(request):
    if(request.method == "POST"):
        customer = customerManagements.objects.get(id= request.POST.get('id'),phone_number = request.POST.get('phone_number'))
        customer.delete(    )
        try:
            pr = purchaseDetails.objects.filter(
                email=request.POST.get('email'),
                mobile=request.POST.get('phone_number')
                ).delete()
          
        except purchaseDetails.DoesNotExist:
             pass
    return redirect('CustomerDetails')
def CustomerDetails(request):
    customers = customerManagements.objects.all()

    context = {
        'customers' : customers
    }

    return render(request, 'customerDetails.html',context)


def PurchaseDetails(request):
    pds = purchaseDetails.objects.all()

    context = {
        'purchaseDtl' : pds
    }

    return render(request, 'purchaseDetails.html',context)



def AddPurchaseDetail(request):

    if request.method == "POST":
       form = PurchaseForm(request.POST)
       if form.is_valid():
           form.save()
           print("data saved ")
           return redirect("AddPurchaseDetail")
       else:
           return render(request,"AddPurchaseDetails.html",{'form':form})
    else:
        form = PurchaseForm()
        return render(request,'AddPurchaseDetails.html',{'form':form})
    

def DealerUpdate(request):
    if(request.method == "POST"):
        dealer = Dealers.objects.get(id= request.POST.get('id'))
        dealer.dealerName = request.POST.get('dealer_name')
        dealer.address = request.POST.get('address')
        dealer.phone_number = request.POST.get('phone_number')
        dealer.email = request.POST.get('email')

        dealer.save()
        
    return redirect('dealerDetails')

def DealerDetails(request):
    dls = Dealers.objects.all()
    print("Dealer count:", dls.count())
    print(dls)
    context = {
        'dealer' : dls
    }

    return render(request, 'dealerDetails.html',context)


def AddDealer(request):

    if request.method == "POST":

        form = DealerForm(request.POST)
        if form.is_valid():
            form.save()
            print("data saved")
            return redirect("AddDealer")
        else:
            return render(request,'AddDealer.html',{
                'form'  : form
            })
    else:
        form = DealerForm()
        return render(request,'AddDealer.html',{
            'form':form
        })

def MedicineUpdate(request):
    md = medicineDetails.objects.get(medicineId=request.POST.get('MedicineId'))
    md.medicineName = request.POST.get('medicineName')
    md.dealerName = request.POST.get('dealerName')
    md.price = request.POST.get('price')
    md.stock = request.POST.get('stock')
    md.description  = request.POST.get('description')

    md.save()
    return redirect('MedicineDetails')

def MedicineDetails(request):

    md = medicineDetails.objects.all()

    context = {
        'mds' : md
    }

    return render(request, 'medicineDetails.html',context)


def AddMedicine(request):

    if request.method == "POST":

        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            print("data saved")
            return  redirect('AddMedicine')
        else :
            return render(request,'AddMedicine.html',
                   {'form':form})
            
    else:
        form = MedicineForm()
        return render(request,'AddMedicine.html',{'form':form})


def EmployeUpdate(request):
    emp = employDetails.objects.get(id=request.POST.get('id'))
    emp.first_name = request.POST.get('first_name')
    emp.last_name = request.POST.get('last_name')
    emp.address = request.POST.get('address')
    emp.email = request.POST.get('email')
    emp.dateOfjoin = request.POST.get('date_of_join')
    emp.phone_number = request.POST.get('phone_number')
    emp.save()
    return redirect("EmployeDetails")

def EmployeDetails(request):
    emp = employDetails.objects.all()

    context = {
        'employe' : emp
    }

    return render(request, 'employeDetails.html',context)


def AddEmploye(request):

    if request.method == "POST":

       
        form = EmployForm(request.POST)

        if form.is_valid() :

                form.save() 
                print("Data saved")
                return redirect("AddEmploye")
        else :
              return render(request, 'AddEmploye.html', {
                'form': form
            })
        
    else :
        form  = EmployForm()

        return render(request, 'AddEmploye.html',{
            'form': form 
        })