from django import forms
from .models import Patient
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ['name', 'age', 'gender', 'address', 'contact']
        widgets = {
            'name': forms.TextInput(attrs={'placeholder': 'Enter patient name'}),
            'age': forms.NumberInput(attrs={'placeholder': 'Enter age', 'min': '0', 'max': '150'}),
            'gender': forms.Select(choices=[('', 'Select gender'), ('Male', 'Male'), ('Female', 'Female'), ('Other', 'Other')]),
            'address': forms.TextInput(attrs={'placeholder': 'Enter address'}),
            'contact': forms.TextInput(attrs={'placeholder': 'Enter contact number'}),
        }
        labels = {
            'name': 'Full Name',
            'age': 'Age',
            'gender': 'Gender',
            'address': 'Address',
            'contact': 'Contact Number',
        }
       
    def clean_age(self):
        age = self.cleaned_data.get('age')
        if age and (age < 0 or age > 150):
            raise forms.ValidationError('Age must be between 0 and 150 years.')
        return age
    
    def clean_contact(self):
        contact = self.cleaned_data.get('contact')
        if contact and len(contact) < 10:
            raise forms.ValidationError('Contact number must be at least 10 digits.')
        return contact 



class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'password1', 'password2']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Enter username'}),
            'password1': forms.PasswordInput(attrs={'placeholder': 'Enter password'}),
            'password2': forms.PasswordInput(attrs={'placeholder': 'Confirm password'}),
        }

        labels = {
            'username': 'Username',
            'password1': 'Password',
            'password2': 'Confirm Password',
        }

        #clean_ data
        def clean_username(self):
            username = self.cleaned_data.get('username')
            if Registration.objects.filter(username=username).exists():
                raise forms.ValidationError('Username already exists.')
            return username
        
        def clean_password2(self):
            password1 = self.cleaned_data.get('password1')
            password2 = self.cleaned_data.get('password2')
           