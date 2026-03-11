from django import forms
from .models import Review
from django.contrib.auth.models import User

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating','text']
        widgets = {
            'rating': forms.Select(choices=[(5,'5'),(4,'4'),(3,'3'),(2,'2'),(1,'1')]),
            'text': forms.Textarea(attrs={'rows':3, 'class':'form-control'})
        }

class SignUpForm(forms.ModelForm):
    password = forms.CharField(widget=forms.PasswordInput)
    class Meta:
        model = User
        fields = ['username','email','password']
