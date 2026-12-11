# Uncomment the imports before you add the code
# from django.urls import path
from django.conf.urls.static import static
from django.conf import settings
# from . import views

app_name = 'djangoapp'
urlpatterns = [
    # # path for registration

    # path for login
    # path(route='login', view=views.login_user, name='login'),

    # path for dealer reviews view

    # path for add a review view

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


# CAPSTONE AUTH ROUTES
from django.urls import path
from . import views

urlpatterns += [
    path("login", views.login_user, name="login"),
    path("logout", views.logout_request, name="logout"),
    path("register", views.registration, name="register"),
]


# CAPSTONE DEALER ROUTES
urlpatterns += [
    path("get_dealers", views.get_dealerships),
    path("get_dealers/<str:state>", views.get_dealerships),
    path("dealer/<int:dealer_id>", views.get_dealer_details),
    path("reviews/dealer/<int:dealer_id>", views.get_dealer_reviews),
]


# CAPSTONE CAR ROUTES
urlpatterns += [
    path("get_cars", views.get_cars),
    path("get_car_makes", views.get_car_makes),
]


# CAPSTONE REVIEW ROUTE
urlpatterns += [
    path("add_review", views.add_review),
]
