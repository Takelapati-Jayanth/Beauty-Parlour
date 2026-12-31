from django.shortcuts import render,redirect
from django.views import View
from django.contrib.auth.decorators import login_not_required
from django.utils.decorators import method_decorator
from .forms import LoginForm
from django.contrib.auth import authenticate,login,logout
# Create your views here.

@method_decorator(login_not_required,name='dispatch')
class UserLogin(View):
    def get(self,request):
        form=LoginForm()
        return render(request,'loginform.html',{'form':form})
    def post(self,request):
        form=LoginForm(request.POST)
        if(form.is_valid()==True):
            user=form.cleaned_data['username']
            password=form.cleaned_data['password']
            authobj=authenticate(request,username=user,password=password)
            if authobj is not None:
                login(request,authobj)
                return redirect('homeurl')
            form.add_error(None,'Invalid User name or password')
        return render(request,'loginform.html',{'form':form})    


class UserLogOut(View):
    def get(self,request):
        return redirect('homeurl')
    def post(self,request):
        logout(request)
        return redirect('loginurl')