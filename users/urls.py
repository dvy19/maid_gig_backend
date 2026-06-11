
from django.urls import path

from .views import RegisterView, LoginView, dashboard, home


urlpatterns = [

     path(
        "",
        home,
        name="home"
    ),

    path(
        "dashboard/",
        dashboard,
        name="dashboard"
    ),

    path("register/", RegisterView.as_view() , name="register"),
    path('login/', LoginView.as_view(), name="login")

]