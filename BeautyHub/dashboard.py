from datetime import datetime
from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.db.models import Sum, Count
from django.shortcuts import render
from django.utils import timezone
from Servicess.models import Services
from Expenses.models import Expenses


def period(year, month=None):
    """Start and end of a month, or of a whole year, in local time."""
    start = datetime(year, month or 1, 1)
    if month is None or month == 12:
        end = datetime(year + 1, 1, 1)
    else:
        end = datetime(year, month + 1, 1)
    return timezone.make_aware(start), timezone.make_aware(end)


def totals(services, expenses):
    s = services.aggregate(amt=Sum('service_amount'), n=Count('service_no'))
    revenue = s['amt'] or Decimal('0')
    expense = expenses.aggregate(amt=Sum('exp_price'))['amt'] or Decimal('0')
    return {'revenue': revenue, 'expense': expense, 'profit': revenue - expense, 'count': s['n']}


def between(start, end):
    return (Services.objects.filter(date__gte=start, date__lt=end),
            Expenses.objects.filter(date__gte=start, date__lt=end))


@login_required
def dashboard(request):
    today = timezone.localdate()
    try:
        chosen = datetime.strptime(request.GET.get('month', ''), '%Y-%m')
        if not 2000 <= chosen.year <= 2100:
            raise ValueError
    except ValueError:
        chosen = datetime(today.year, today.month, 1)
    year, month = chosen.year, chosen.month

    try:
        picked_year = int(request.GET.get('year', today.year))
    except ValueError:
        picked_year = today.year
    if not 2000 <= picked_year <= 2100:
        picked_year = today.year

    services = between(*period(year, month))[0]

    return render(request, 'dashboard.html', {
        'selected': f'{year}-{month:02d}', 'year': year, 'monthname': chosen.strftime('%B'),
        'month': totals(*between(*period(year, month))),
        'picked_year': picked_year, 'yr': totals(*between(*period(picked_year))),
        'total': totals(Services.objects.all(), Expenses.objects.all()),
        'top': services.order_by('-service_amount', '-date').first()})
