"""Flight search tools for the Flight Agent.

Data source: Contoso Travel flight inventory (20 flights, 5 route pairs).
"""

from typing import Annotated

# ── Embedded flight inventory ────────────────────────────────────────────────
FLIGHTS = [
    {"flight_id": "CT-FL-001", "airline": "Contoso Airways", "origin": "Seattle", "destination": "Paris", "departure_date": "2025-08-15", "departure_time": "08:30", "arrival_time": "04:30+1", "price_usd": 750.00, "cabin_class": "Economy", "available_seats": 42},
    {"flight_id": "CT-FL-002", "airline": "Contoso Airways", "origin": "Seattle", "destination": "Paris", "departure_date": "2025-08-15", "departure_time": "14:00", "arrival_time": "10:00+1", "price_usd": 1450.00, "cabin_class": "Business", "available_seats": 12},
    {"flight_id": "CT-FL-003", "airline": "Contoso Airways", "origin": "Paris", "destination": "Seattle", "departure_date": "2025-08-22", "departure_time": "11:00", "arrival_time": "14:00", "price_usd": 780.00, "cabin_class": "Economy", "available_seats": 38},
    {"flight_id": "CT-FL-004", "airline": "Contoso Airways", "origin": "Paris", "destination": "Seattle", "departure_date": "2025-08-22", "departure_time": "18:00", "arrival_time": "21:00", "price_usd": 1520.00, "cabin_class": "Business", "available_seats": 8},
    {"flight_id": "CT-FL-005", "airline": "Atlantic Jet", "origin": "New York", "destination": "London", "departure_date": "2025-09-01", "departure_time": "19:00", "arrival_time": "07:00+1", "price_usd": 620.00, "cabin_class": "Economy", "available_seats": 55},
    {"flight_id": "CT-FL-006", "airline": "Atlantic Jet", "origin": "New York", "destination": "London", "departure_date": "2025-09-01", "departure_time": "22:00", "arrival_time": "10:00+1", "price_usd": 2100.00, "cabin_class": "First", "available_seats": 4},
    {"flight_id": "CT-FL-007", "airline": "Atlantic Jet", "origin": "London", "destination": "New York", "departure_date": "2025-09-10", "departure_time": "09:00", "arrival_time": "12:00", "price_usd": 650.00, "cabin_class": "Economy", "available_seats": 48},
    {"flight_id": "CT-FL-008", "airline": "Atlantic Jet", "origin": "London", "destination": "New York", "departure_date": "2025-09-10", "departure_time": "15:00", "arrival_time": "18:00", "price_usd": 1380.00, "cabin_class": "Business", "available_seats": 10},
    {"flight_id": "CT-FL-009", "airline": "Pacific Wings", "origin": "San Francisco", "destination": "Tokyo", "departure_date": "2025-10-05", "departure_time": "13:00", "arrival_time": "17:00+1", "price_usd": 890.00, "cabin_class": "Economy", "available_seats": 60},
    {"flight_id": "CT-FL-010", "airline": "Pacific Wings", "origin": "San Francisco", "destination": "Tokyo", "departure_date": "2025-10-05", "departure_time": "23:00", "arrival_time": "05:00+2", "price_usd": 2450.00, "cabin_class": "Business", "available_seats": 6},
    {"flight_id": "CT-FL-011", "airline": "Pacific Wings", "origin": "Tokyo", "destination": "San Francisco", "departure_date": "2025-10-15", "departure_time": "10:00", "arrival_time": "06:00", "price_usd": 920.00, "cabin_class": "Economy", "available_seats": 52},
    {"flight_id": "CT-FL-012", "airline": "Pacific Wings", "origin": "Tokyo", "destination": "San Francisco", "departure_date": "2025-10-15", "departure_time": "22:00", "arrival_time": "18:00", "price_usd": 2500.00, "cabin_class": "First", "available_seats": 3},
    {"flight_id": "CT-FL-013", "airline": "EuroStar Air", "origin": "Chicago", "destination": "Rome", "departure_date": "2025-11-01", "departure_time": "16:00", "arrival_time": "08:00+1", "price_usd": 710.00, "cabin_class": "Economy", "available_seats": 45},
    {"flight_id": "CT-FL-014", "airline": "EuroStar Air", "origin": "Chicago", "destination": "Rome", "departure_date": "2025-11-01", "departure_time": "20:00", "arrival_time": "12:00+1", "price_usd": 1680.00, "cabin_class": "Business", "available_seats": 9},
    {"flight_id": "CT-FL-015", "airline": "EuroStar Air", "origin": "Rome", "destination": "Chicago", "departure_date": "2025-11-10", "departure_time": "07:00", "arrival_time": "12:00", "price_usd": 740.00, "cabin_class": "Economy", "available_seats": 40},
    {"flight_id": "CT-FL-016", "airline": "EuroStar Air", "origin": "Rome", "destination": "Chicago", "departure_date": "2025-11-10", "departure_time": "14:00", "arrival_time": "19:00", "price_usd": 1700.00, "cabin_class": "Business", "available_seats": 7},
    {"flight_id": "CT-FL-017", "airline": "SunBird Airlines", "origin": "Denver", "destination": "Cancún", "departure_date": "2025-12-20", "departure_time": "06:00", "arrival_time": "11:30", "price_usd": 480.00, "cabin_class": "Economy", "available_seats": 70},
    {"flight_id": "CT-FL-018", "airline": "SunBird Airlines", "origin": "Denver", "destination": "Cancún", "departure_date": "2025-12-20", "departure_time": "10:00", "arrival_time": "15:30", "price_usd": 950.00, "cabin_class": "Business", "available_seats": 15},
    {"flight_id": "CT-FL-019", "airline": "SunBird Airlines", "origin": "Cancún", "destination": "Denver", "departure_date": "2025-12-28", "departure_time": "14:00", "arrival_time": "18:30", "price_usd": 510.00, "cabin_class": "Economy", "available_seats": 65},
    {"flight_id": "CT-FL-020", "airline": "SunBird Airlines", "origin": "Cancún", "destination": "Denver", "departure_date": "2025-12-28", "departure_time": "08:00", "arrival_time": "12:30", "price_usd": 980.00, "cabin_class": "Business", "available_seats": 11},
]


def search_flights(
    origin: Annotated[str, "Departure city name (e.g. 'Seattle', 'New York')"],
    destination: Annotated[str, "Arrival city name (e.g. 'Paris', 'London')"],
    departure_date: Annotated[str, "Departure date in YYYY-MM-DD format"] = "",
    cabin_class: Annotated[str, "Cabin class: Economy, Business, or First (optional)"] = "",
    max_price: Annotated[float, "Maximum ticket price in USD (optional)"] = 0,
) -> str:
    """Search Contoso Travel flight inventory by route, date, class, and price."""
    origin_lower = origin.strip().lower()
    destination_lower = destination.strip().lower()

    results = [
        f for f in FLIGHTS
        if f["origin"].lower() == origin_lower
        and f["destination"].lower() == destination_lower
        and f["available_seats"] > 0
    ]

    if departure_date:
        results = [f for f in results if f["departure_date"] == departure_date.strip()]

    if cabin_class:
        results = [f for f in results if f["cabin_class"].lower() == cabin_class.strip().lower()]

    if max_price > 0:
        results = [f for f in results if f["price_usd"] <= max_price]

    if not results:
        return f"No flights found from {origin} to {destination}." + (
            f" Try adjusting your date or budget filters." if departure_date or max_price else ""
        )

    lines = [f"Found {len(results)} flight(s) from {origin} to {destination}:\n"]
    for f in results:
        lines.append(
            f"  {f['flight_id']}  {f['airline']}  {f['departure_date']} "
            f"{f['departure_time']}→{f['arrival_time']}  "
            f"{f['cabin_class']}  ${f['price_usd']:.0f}  "
            f"({f['available_seats']} seats left)"
        )
    return "\n".join(lines)


def get_flight_details(
    flight_id: Annotated[str, "Flight ID (e.g. 'CT-FL-001')"],
) -> str:
    """Get full details for a specific flight by its ID."""
    flight_id_upper = flight_id.strip().upper()
    flight = next((f for f in FLIGHTS if f["flight_id"] == flight_id_upper), None)
    if not flight:
        return f"No flight found with ID {flight_id}."
    return (
        f"Flight {flight['flight_id']}\n"
        f"  Airline:    {flight['airline']}\n"
        f"  Route:      {flight['origin']} → {flight['destination']}\n"
        f"  Date:       {flight['departure_date']}\n"
        f"  Departs:    {flight['departure_time']}\n"
        f"  Arrives:    {flight['arrival_time']}\n"
        f"  Cabin:      {flight['cabin_class']}\n"
        f"  Price:      ${flight['price_usd']:.2f}\n"
        f"  Available:  {flight['available_seats']} seats"
    )
