from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .models import Customer


@login_required
def customer_list(request):
    q = request.GET.get('q', '').strip()
    customers = Customer.objects.all()
    if q:
        customers = customers.filter(full_name__icontains=q)
    return render(request, 'customers/list.html', {'customers': customers, 'q': q})


@login_required
def customer_create(request):
    if request.method == 'POST':
        customer = Customer(
            full_name=request.POST.get('full_name', '').strip(),
            phone=request.POST.get('phone', '').strip(),
            email=request.POST.get('email', '').strip(),
            address=request.POST.get('address', '').strip(),
        )
        customer.save()
        messages.success(request, 'Customer created successfully.')
        return redirect('customer_list')
    return render(request, 'customers/form.html', {'customer': None})


@login_required
def customer_update(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.full_name = request.POST.get('full_name', '').strip()
        customer.phone = request.POST.get('phone', '').strip()
        customer.email = request.POST.get('email', '').strip()
        customer.address = request.POST.get('address', '').strip()
        customer.save()
        messages.success(request, 'Customer updated successfully.')
        return redirect('customer_list')
    return render(request, 'customers/form.html', {'customer': customer})


@login_required
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        messages.success(request, 'Customer deleted successfully.')
    return redirect('customer_list')
