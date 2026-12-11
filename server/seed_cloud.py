import os
import json
from pathlib import Path

os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "djangoproj.settings_cloud"
)

import django
django.setup()

from djangoapp.models import CarMake, CarModel

path = (
    Path(__file__).resolve().parent
    / "database/data/car_records.json"
)

data = json.loads(path.read_text())

for car in data["cars"]:
    make, _ = CarMake.objects.get_or_create(
        name=car["make"]
    )

    CarModel.objects.get_or_create(
        car_make=make,
        name=car["model"],
        dealer_id=car.get("dealer_id", 1),
        type=car["bodyType"],
        year=car["year"]
    )

print("Car makes:", CarMake.objects.count())
print("Car models:", CarModel.objects.count())
print("CAR DATABASE READY")
