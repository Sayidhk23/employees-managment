from django.shortcuts import render, redirect, get_object_or_404

from .forms import EmployeeForm
from .models import Employee


def home(request):
    employee = Employee.objects.filter(status='ACTIVE')
    return render(request, 'home.html',{'employee': employee})


def add_employee(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
        return redirect('home')
    form = EmployeeForm()
    return render(request, 'add_employee.html', {'form': form})


def update(request, emp_id):
    employees = get_object_or_404(Employee, id=emp_id)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, request.FILES, instance=employees)
        if form.is_valid():
            form.save()
        return redirect('home')
    form = EmployeeForm(instance=employees)
    return render(request, 'update_form.html', {'form': form})


def delete_employee(request, emp_id):
    employees = get_object_or_404(Employee, id=emp_id)
    employees.status = 'INACTIVE'
    employees.save()
    return redirect('home')


def detail_employee(request, emp_id):
    employees = Employee.objects.filter(id=emp_id)
    return render(request, 'employee_detail.html', {'employees': employees})

# Create your views here.
# name: admin ,password: 1234