from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from django.contrib import messages
from django.shortcuts import redirect
from BeautyHub.dashboard import period
from django.shortcuts import render
from django.views import View
from django.contrib.auth.decorators import login_required
from django.utils.decorators import method_decorator
from .models import Services
from django.utils import timezone
from django.db.models import Sum
from datetime import datetime
# Create your views here.
@method_decorator(login_required,name='dispatch')
class AddService(View):
    def get(self,request):
        return render(request,'addservice.html')
    def post(self,request):
        cname=request.POST['customer_name']
        cnumber=request.POST['customer_mobile']
        sname=request.POST['service_name']
        sprice=float(request.POST['service_price'])
        serviceobj=Services.objects.create(coustmer_name=cname,coustmer_mobile=cnumber,service_type=sname,service_amount=sprice)
        messages.success(request,'Service added')
        return redirect('addserviceurl')

@method_decorator(login_required,name='dispatch')
class ServiceHistoryView(View):
    def get(self,request):
        selected_month=request.GET.get('month')
        curr_date=timezone.localdate()
        if selected_month:
            curr_year,curr_month=selected_month.split('-')
            month_name=datetime.strptime(f"{curr_year}-{curr_month}","%Y-%m").strftime('%B')

        else:
            curr_month=curr_date.month
            curr_year=curr_date.year
            month_name=datetime.strptime(f"{curr_year}-{curr_month}","%Y-%m").strftime('%B')

        month_obj=Services.objects.filter(date__gte=period(int(curr_year),int(curr_month))[0],date__lt=period(int(curr_year),int(curr_month))[1])
        curr_year=request.GET.get('year') or curr_date.year
        year_obj=Services.objects.filter(date__gte=period(int(curr_year))[0],date__lt=period(int(curr_year))[1])
        month_revenue=0
        for i in month_obj:
            month_revenue+=i.service_amount
        year_revenue=0
        for j in year_obj:
            year_revenue+=j.service_amount
        return render(request,'servicehistory.html',{'monthrevenue':month_revenue,
                                                     'yearrevenue':year_revenue,
                                                     'monthobj':month_obj,
                                                     'monthname':month_name,
                                                     'year':curr_year,
                                                     'selected_month':selected_month or '',
                                                     'selected_year':curr_year})

    def post(self,request):
        pass