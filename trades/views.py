from django.contrib.auth.decorators import login_required
from django.shortcuts import render,redirect
from django.http import HttpResponse
from .models import Trade
from .forms import TradeForm
from django.shortcuts import get_object_or_404


# Create your views here.
@login_required
def home(request):
  #return HttpResponse(" Welcome to My Trade Tracker!!!")
  #return render(request,"home.html",{"name":"nikita"})


  #trades=Trade.objects.all() 
  #return render(request,"home.html",{"trades":trades})

   trades=Trade.objects.filter(owner=request.user)
   return render(request,"home.html",{"trades":trades})

@login_required
def add_trade(request):
  form=TradeForm(request.POST or None)
  if form.is_valid():
    trade=form.save(commit=False)
    trade.owner=request.user
    trade.save()
    return redirect("/")
  return render(request,"add.html",{"form":form})

@login_required
def edit_trade(request,id):
  #trade=Trade.objects.get(id=id)
  trade=get_object_or_404(Trade,id=id,owner=request.user)
  form=TradeForm(request.POST or None,instance=trade)
  if form.is_valid():
    form.save()
    return redirect("/")
  return render(request,"add.html",{"form":form})

@login_required
def delete_trade(request,id):
  if request.method=="POST":
    #Trade.objects.get(id=id).delete()
    get_object_or_404(Trade,id=id,owner=request.user).delete()
  return redirect("/")

def about(request):
  return render(request,"about.html")

def contact(request):
  return HttpResponse ("Contact Page")

