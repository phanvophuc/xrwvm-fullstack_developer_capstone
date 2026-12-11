# Uncomment the required imports before adding the code

# from django.shortcuts import render
# from django.http import HttpResponseRedirect, HttpResponse
# from django.contrib.auth.models import User
# from django.shortcuts import get_object_or_404, render, redirect
# from django.contrib.auth import logout
# from django.contrib import messages
# from datetime import datetime

from django.http import JsonResponse
from django.contrib.auth import login, authenticate
import logging
import json
from django.views.decorators.csrf import csrf_exempt
# from .populate import initiate


# Get an instance of a logger
logger = logging.getLogger(__name__)


# Create your views here.

# Create a `login_request` view to handle sign in request
@csrf_exempt
def login_user(request):
    # Get username and password from request.POST dictionary
    data = json.loads(request.body)
    username = data['userName']
    password = data['password']
    # Try to check if provide credential can be authenticated
    user = authenticate(username=username, password=password)
    data = {"userName": username}
    if user is not None:
        # If user is valid, call login method to login current user
        login(request, user)
        data = {"userName": username, "status": "Authenticated"}
    return JsonResponse(data)

# Create a `logout_request` view to handle sign out request
# def logout_request(request):
# ...

# Create a `registration` view to handle sign up request
# @csrf_exempt
# def registration(request):
# ...

# # Update the `get_dealerships` view to render the index page with
# a list of dealerships
# def get_dealerships(request):
# ...

# Create a `get_dealer_reviews` view to render the reviews of a dealer
# def get_dealer_reviews(request,dealer_id):
# ...

# Create a `get_dealer_details` view to render the dealer details
# def get_dealer_details(request, dealer_id):
# ...

# Create a `add_review` view to submit a review
# def add_review(request):
# ...


# CAPSTONE AUTHENTICATION
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.db import IntegrityError
from django.views.decorators.http import require_POST

def logout_request(request):
    logout(request)
    return JsonResponse({"status": "Logged out"})

@csrf_exempt
@require_POST
def registration(request):
    try:
        data = json.loads(request.body)
        username = data.get("userName") or data.get("username")
        password = data.get("password")
        first_name = data.get("firstName", "")
        last_name = data.get("lastName", "")
        email = data.get("email", "")

        if not all([username, password, first_name, last_name, email]):
            return JsonResponse(
                {"status": "Error", "message": "All fields are required"},
                status=400
            )

        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            email=email
        )

        login(request, user)

        return JsonResponse({
            "userName": username,
            "status": "Authenticated"
        })

    except IntegrityError:
        return JsonResponse(
            {"status": "Error", "message": "Username already exists"},
            status=409
        )
    except (ValueError, TypeError):
        return JsonResponse(
            {"status": "Error", "message": "Invalid request"},
            status=400
        )


# CAPSTONE DEALER VIEWS
from .restapis import get_request
from .restapis import analyze_review_sentiments, post_review
import requests

def get_dealerships(request, state="All"):
    try:
        endpoint = "/fetchDealers"
        if state != "All":
            endpoint += "/" + state
        dealers = get_request(endpoint)
        return JsonResponse({"status": 200, "dealers": dealers})
    except requests.RequestException:
        return JsonResponse({"status": 502}, status=502)

def get_dealer_details(request, dealer_id):
    try:
        dealer = get_request("/fetchDealer/" + str(dealer_id))
        return JsonResponse({"status": 200, "dealer": dealer})
    except requests.RequestException:
        return JsonResponse({"status": 502}, status=502)

def get_dealer_reviews(request, dealer_id):
    try:
        reviews = get_request("/fetchReviews/dealer/" + str(dealer_id))
        for review in reviews:
            try:
                result = analyze_review_sentiments(review["review"])
                review["sentiment"] = result["sentiment"]
            except requests.RequestException:
                review["sentiment"] = None
        return JsonResponse({"status": 200, "reviews": reviews})
    except requests.RequestException:
        return JsonResponse({"status": 502}, status=502)


# CAPSTONE CAR API
from .models import CarMake, CarModel

def get_cars(request):
    cars = [
        {
            "CarMake": car.car_make.name,
            "CarModel": car.name,
            "year": car.year,
            "type": car.type
        }
        for car in CarModel.objects.select_related("car_make")
    ]
    return JsonResponse({"CarModels": cars})

def get_car_makes(request):
    makes = list(CarMake.objects.values(
        "id", "name", "description"
    ))
    return JsonResponse({"CarMakes": makes})


# CAPSTONE ADD REVIEW
import json
import requests
from datetime import date
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import CarModel
from .restapis import get_request, post_review

@require_POST
def add_review(request):
    if not request.user.is_authenticated:
        return JsonResponse(
            {"status": 401, "message": "Login required"},
            status=401
        )

    try:
        data = json.loads(request.body)

        dealer_id = int(data["dealership"])
        review = data["review"].strip()
        car_year = int(data["car_year"])
        purchase_date = date.fromisoformat(data["purchase_date"])

        if not review or not 2015 <= car_year <= 2023:
            raise ValueError("Invalid review or year")

        if not CarModel.objects.filter(
            car_make__name=data["car_make"],
            name=data["car_model"]
        ).exists():
            raise ValueError("Invalid car model")

        if not get_request("/fetchDealer/" + str(dealer_id)):
            raise ValueError("Invalid dealership")

        payload = {
            "name": request.user.get_full_name()
                    or request.user.username,
            "dealership": dealer_id,
            "review": review,
            "purchase": True,
            "purchase_date": purchase_date.isoformat(),
            "car_make": data["car_make"],
            "car_model": data["car_model"],
            "car_year": car_year
        }

        result = post_review(payload)

        return JsonResponse({
            "status": 200,
            "review": result
        })

    except (ValueError, KeyError, TypeError, AttributeError):
        return JsonResponse(
            {"status": 400, "message": "Invalid review data"},
            status=400
        )

    except requests.RequestException:
        return JsonResponse(
            {"status": 502, "message": "Backend unavailable"},
            status=502
        )
