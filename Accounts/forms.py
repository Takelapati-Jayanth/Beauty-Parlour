from django import forms

class LoginForm(forms.Form):
    username=forms.CharField(max_length=20,widget=forms.TextInput(attrs={'placeholder':'Enter User Name'}))
    password=forms.CharField(widget=forms.PasswordInput(attrs={'placeholder':'Enter Your Password'}))
