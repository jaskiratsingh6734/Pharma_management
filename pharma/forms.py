from django import forms
from .models import *
error_msg = {
            'phone_number' : {
                  'required': 'Phone number is required.',
                'unique' : 'Entered phone number is already registered.',
                  'max_length' : 'phone number should not exceeds 10 digits'
            },
            'email' : {
                'required': 'Email address is required.',
                'invalid': 'Enter a valid email address.',
                'unique': 'This email is already registered.',
                'max_length': 'Email is too long.',
            },
          'first_name' : {
                'required': 'First name is required.',
          },
          'last_name' : { 
              'required': 'last name is required.'},
            'dealerName' : {
                'required': 'Dealer name is required.',
          },
          'address' :{
                'required': 'address is required.',

          },
          'medicineId' :{
                'required': 'MedicineID is required.',
                 'unique': 'This MedicineID is already registered.',
          },
          'medicineName' :{
                'required': 'Medicine name is required.',
                 'unique': 'This Medicine name is already registered.',
          },
          'price' :{
                'required': 'price is required.',

          },
          'stock' :{
                'required': 'stock is required.',

          },
          'description' :{
                'required': 'Description is required.',

          },
          'product_name':{
                'required': 'product name is required.',

          },
          'quantity' :{
                'required': 'quantity is required.',

          }
        }
class CustomerForm(forms.ModelForm):

    class Meta:
        model = customerManagements
        fields = '__all__'
        error_messages = error_msg


class EmployForm(forms.ModelForm):

    class Meta:
        model = employDetails
        fields = '__all__'
        error_messages = error_msg

class DealerForm(forms.ModelForm):

    class Meta:
        model = Dealers
        fields = '__all__'
        error_messages = error_msg 


class MedicineForm(forms.ModelForm):

    class Meta:
        model = medicineDetails
        fields = '__all__'
        error_messages = error_msg

class PurchaseForm(forms.ModelForm):

    class Meta:
        model = purchaseDetails
        exclude = ['Totalprice']
        error_messages = error_msg