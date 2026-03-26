"""Car rental search tools for the Car Rental Agent.

Data source: Contoso Travel car rental inventory (15 rentals, 5 cities).
"""

from typing import Annotated

# ── Embedded car rental inventory ────────────────────────────────────────────
CAR_RENTALS = [
    {"rental_id": "CT-CR-001", "company": "Contoso Car Rentals", "city": "Paris", "car_type": "Economy", "price_per_day_usd": 45.00, "available": True, "pickup_date": "2025-08-15", "return_date": "2025-08-30"},
    {"rental_id": "CT-CR-002", "company": "Contoso Car Rentals", "city": "Paris", "car_type": "SUV", "price_per_day_usd": 85.00, "available": True, "pickup_date": "2025-08-15", "return_date": "2025-08-30"},
    {"rental_id": "CT-CR-003", "company": "EuroDrive", "city": "Paris", "car_type": "Luxury", "price_per_day_usd": 150.00, "available": True, "pickup_date": "2025-08-15", "return_date": "2025-08-30"},
    {"rental_id": "CT-CR-004", "company": "Contoso Car Rentals", "city": "London", "car_type": "Economy", "price_per_day_usd": 50.00, "available": True, "pickup_date": "2025-09-01", "return_date": "2025-09-15"},
    {"rental_id": "CT-CR-005", "company": "Contoso Car Rentals", "city": "London", "car_type": "SUV", "price_per_day_usd": 95.00, "available": True, "pickup_date": "2025-09-01", "return_date": "2025-09-15"},
    {"rental_id": "CT-CR-006", "company": "BritCars", "city": "London", "car_type": "Luxury", "price_per_day_usd": 175.00, "available": False, "pickup_date": "2025-09-01", "return_date": "2025-09-15"},
    {"rental_id": "CT-CR-007", "company": "Contoso Car Rentals", "city": "Tokyo", "car_type": "Economy", "price_per_day_usd": 55.00, "available": True, "pickup_date": "2025-10-05", "return_date": "2025-10-20"},
    {"rental_id": "CT-CR-008", "company": "NipponRide", "city": "Tokyo", "car_type": "Minivan", "price_per_day_usd": 90.00, "available": True, "pickup_date": "2025-10-05", "return_date": "2025-10-20"},
    {"rental_id": "CT-CR-009", "company": "NipponRide", "city": "Tokyo", "car_type": "Luxury", "price_per_day_usd": 200.00, "available": True, "pickup_date": "2025-10-05", "return_date": "2025-10-20"},
    {"rental_id": "CT-CR-010", "company": "Contoso Car Rentals", "city": "Rome", "car_type": "Economy", "price_per_day_usd": 40.00, "available": True, "pickup_date": "2025-11-01", "return_date": "2025-11-15"},
    {"rental_id": "CT-CR-011", "company": "ItaliaWheels", "city": "Rome", "car_type": "SUV", "price_per_day_usd": 80.00, "available": True, "pickup_date": "2025-11-01", "return_date": "2025-11-15"},
    {"rental_id": "CT-CR-012", "company": "ItaliaWheels", "city": "Rome", "car_type": "Luxury", "price_per_day_usd": 160.00, "available": False, "pickup_date": "2025-11-01", "return_date": "2025-11-15"},
    {"rental_id": "CT-CR-013", "company": "Contoso Car Rentals", "city": "Cancún", "car_type": "Economy", "price_per_day_usd": 35.00, "available": True, "pickup_date": "2025-12-20", "return_date": "2026-01-05"},
    {"rental_id": "CT-CR-014", "company": "SolRentals", "city": "Cancún", "car_type": "SUV", "price_per_day_usd": 70.00, "available": True, "pickup_date": "2025-12-20", "return_date": "2026-01-05"},
    {"rental_id": "CT-CR-015", "company": "SolRentals", "city": "Cancún", "car_type": "Minivan", "price_per_day_usd": 65.00, "available": True, "pickup_date": "2025-12-20", "return_date": "2026-01-05"},
]


def search_car_rentals(
    city: Annotated[str, "City name (e.g. 'Paris', 'Tokyo')"],
    car_type: Annotated[str, "Vehicle type: Economy, SUV, Luxury, or Minivan (optional)"] = "",
    pickup_date: Annotated[str, "Pickup date in YYYY-MM-DD format (optional)"] = "",
    return_date: Annotated[str, "Return date in YYYY-MM-DD format (optional)"] = "",
    max_price_per_day: Annotated[float, "Maximum price per day in USD (optional)"] = 0,
) -> str:
    """Search Contoso Travel car rental inventory by city, vehicle type, dates, and price."""
    city_lower = city.strip().lower()

    results = [
        r for r in CAR_RENTALS
        if r["city"].lower() == city_lower
        and r["available"]
    ]

    if car_type:
        results = [r for r in results if r["car_type"].lower() == car_type.strip().lower()]

    if pickup_date:
        results = [r for r in results if r["pickup_date"] <= pickup_date.strip() <= r["return_date"]]

    if max_price_per_day > 0:
        results = [r for r in results if r["price_per_day_usd"] <= max_price_per_day]

    if not results:
        return f"No car rentals found in {city}." + (
            " Try adjusting your vehicle type or budget filters." if car_type or max_price_per_day else ""
        )

    # Calculate total cost if both dates provided
    days = 0
    if pickup_date and return_date:
        from datetime import datetime
        try:
            d1 = datetime.strptime(pickup_date.strip(), "%Y-%m-%d")
            d2 = datetime.strptime(return_date.strip(), "%Y-%m-%d")
            days = (d2 - d1).days
        except ValueError:
            pass

    lines = [f"Found {len(results)} rental(s) in {city}:\n"]
    for r in results:
        total = f"  (Total: ${r['price_per_day_usd'] * days:.0f} for {days} days)" if days > 0 else ""
        lines.append(
            f"  {r['rental_id']}  {r['company']}  {r['car_type']}\n"
            f"        ${r['price_per_day_usd']:.0f}/day{total}\n"
            f"        Available: {r['pickup_date']} to {r['return_date']}"
        )
    return "\n".join(lines)


def get_rental_details(
    rental_id: Annotated[str, "Rental ID (e.g. 'CT-CR-001')"],
) -> str:
    """Get full details for a specific car rental by its ID."""
    rental_id_upper = rental_id.strip().upper()
    rental = next((r for r in CAR_RENTALS if r["rental_id"] == rental_id_upper), None)
    if not rental:
        return f"No rental found with ID {rental_id}."
    return (
        f"Rental {rental['rental_id']}\n"
        f"  Company:    {rental['company']}\n"
        f"  City:       {rental['city']}\n"
        f"  Type:       {rental['car_type']}\n"
        f"  Price:      ${rental['price_per_day_usd']:.2f}/day\n"
        f"  Available:  {'Yes' if rental['available'] else 'No'}\n"
        f"  Dates:      {rental['pickup_date']} to {rental['return_date']}"
    )
