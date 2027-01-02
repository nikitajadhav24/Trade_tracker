from django.contrib.auth.views import LoginView,LogoutView 
from django.contrib import admin
from django.urls import path
from trades.views import home ,about ,contact,contact, add_trade, edit_trade, delete_trade

urlpatterns = [
  path("admin/",admin.site.urls),
  path("login/",LoginView.as_view()),
  path("logout/",LogoutView.as_view()),
  path("",home),
  path("about/",about),
  path("contact/",contact),
  path("add/", add_trade),
  path("edit/<int:id>/", edit_trade),
  path("delete/<int:id>/", delete_trade),
]