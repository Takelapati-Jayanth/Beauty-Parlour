from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.shortcuts import redirect
from BeautyHub.dashboard import period
from django.shortcuts import render
from django.views import View
from .models import Expenses
from django.utils import timezone
from datetime import datetime
# Create your views here.
@method_decorator(login_required,name='dispatch')
class AddExpense(View):
    def get(self,request):
        return render(request,'addexpense.html')
    def post(self,request):
        cause=request.POST['spending_cause']
        cost=request.POST['spending_amount']
        expobj=Expenses.objects.create(exp_cause=cause,exp_price=cost)
        messages.success(request,'Expense added')
        return redirect('addexpenseurl')

@method_decorator(login_required,name='dispatch')
class ViewExpense(View):
    def get(self,request):
        date=timezone.localdate()
        fullmonth=request.GET.get('month')
        if fullmonth:
            curr_year,curr_month=fullmonth.split('-')
            monthname=datetime.strptime(f"{curr_year}-{curr_month}","%Y-%m").strftime("%B")
        else:
            curr_year=date.year
            curr_month=date.month
            monthname=datetime.strptime(f"{curr_year}-{curr_month}","%Y-%m").strftime("%B")

        monthobj=Expenses.objects.filter(date__gte=period(int(curr_year),int(curr_month))[0],date__lt=period(int(curr_year),int(curr_month))[1])
        month_expense=0
        for i in monthobj:
            month_expense+=i.exp_price
        curr_year=request.GET.get('year') or date.year
        yearobj=Expenses.objects.filter(date__gte=period(int(curr_year))[0],date__lt=period(int(curr_year))[1])
        year_expense=0
        for j in yearobj:
            year_expense+=j.exp_price

        return render(request,'expensehistory.html',{'monthobj':monthobj,
                                                     'yearobj':yearobj,
                                                     'monthexpense':month_expense,
                                                     'yearexpense':year_expense,
                                                     'monthname':monthname,
                                                     'year':curr_year})
    def post(self,request):
        pass