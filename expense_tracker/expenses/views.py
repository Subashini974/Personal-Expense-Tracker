# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Expense
from django.contrib.auth.decorators import login_required
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic
from decimal import Decimal
from django.db.models import Sum
from .forms import SignUpForm
from django.contrib.auth import login

# Expense form
class ExpenseForm(forms.ModelForm):
    class Meta:
        model = Expense
        fields = ['category', 'amount', 'date', 'description']

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'


# List all expenses
@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')
    return render(request, 'expenses/expense_list.html', {'expenses': expenses})

# Create expense
@login_required
def expense_create(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'expenses/expense_form.html', {'form': form})

# Edit expense
@login_required
def expense_edit(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'expenses/expense_form.html', {'form': form})

# Delete expense
@login_required
def expense_delete(request, id):
    expense = get_object_or_404(Expense, id=id, user=request.user)
    expense.delete()
    return redirect('expense_list')

@login_required
def expense_list(request):
    expenses = Expense.objects.filter(user=request.user).order_by('-date')

    # Total expenses
    total_expense = float(expenses.aggregate(Sum('amount'))['amount__sum'] or 0)

    # Category-wise chart
    categories = list(expenses.values_list('category', flat=True).distinct())
    category_amounts = [
        float(expenses.filter(category=cat).aggregate(Sum('amount'))['amount__sum'] or 0)
        for cat in categories
    ]

    # Monthly chart data
    months = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    monthly_amounts = [
        float(expenses.filter(date__month=i).aggregate(Sum('amount'))['amount__sum'] or 0)
        for i in range(1,13)
    ]

    return render(request, 'expenses/expense_list.html', {
        'expenses': expenses,
        'total_expense': total_expense,
        'months': months,
        'monthly_amounts': monthly_amounts,
        'categories': categories,
        'category_amounts': category_amounts
    })
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('expense_list')   # <<-- expense list page 
    else:
        form = UserCreationForm()
    return render(request, 'registration/signup.html', {'form': form})