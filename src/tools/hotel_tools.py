"""Hotel search tools for the Hotel Agent.

Data source: Contoso Travel hotel inventory (15 hotels, 5 destination cities).
"""

from typing import Annotated

# ── Embedded hotel inventory ─────────────────────────────────────────────────
HOTELS = [
    {"hotel_id": "CT-HT-001", "name": "Le Marais Grand Hotel", "city": "Paris", "country": "France", "star_rating": 5, "price_per_night_usd": 320.00, "amenities": "WiFi,Pool,Spa,Restaurant,Gym", "available_rooms": 8, "check_in_date": "2025-08-15", "check_out_date": "2025-08-30"},
    {"hotel_id": "CT-HT-002", "name": "Montmartre Budget Inn", "city": "Paris", "country": "France", "star_rating": 3, "price_per_night_usd": 95.00, "amenities": "WiFi,Breakfast", "available_rooms": 22, "check_in_date": "2025-08-15", "check_out_date": "2025-08-30"},
    {"hotel_id": "CT-HT-003", "name": "Seine River Suites", "city": "Paris", "country": "France", "star_rating": 4, "price_per_night_usd": 210.00, "amenities": "WiFi,Restaurant,Gym,River View", "available_rooms": 14, "check_in_date": "2025-08-15", "check_out_date": "2025-08-30"},
    {"hotel_id": "CT-HT-004", "name": "The Westminster Palace", "city": "London", "country": "United Kingdom", "star_rating": 5, "price_per_night_usd": 380.00, "amenities": "WiFi,Pool,Spa,Restaurant,Concierge", "available_rooms": 6, "check_in_date": "2025-09-01", "check_out_date": "2025-09-15"},
    {"hotel_id": "CT-HT-005", "name": "Camden Town Hostel", "city": "London", "country": "United Kingdom", "star_rating": 2, "price_per_night_usd": 65.00, "amenities": "WiFi,Shared Kitchen", "available_rooms": 30, "check_in_date": "2025-09-01", "check_out_date": "2025-09-15"},
    {"hotel_id": "CT-HT-006", "name": "Kensington Gardens Hotel", "city": "London", "country": "United Kingdom", "star_rating": 4, "price_per_night_usd": 245.00, "amenities": "WiFi,Restaurant,Gym,Parking", "available_rooms": 11, "check_in_date": "2025-09-01", "check_out_date": "2025-09-15"},
    {"hotel_id": "CT-HT-007", "name": "Shibuya Sky Tower Hotel", "city": "Tokyo", "country": "Japan", "star_rating": 5, "price_per_night_usd": 290.00, "amenities": "WiFi,Pool,Spa,Restaurant,Rooftop Bar", "available_rooms": 10, "check_in_date": "2025-10-05", "check_out_date": "2025-10-20"},
    {"hotel_id": "CT-HT-008", "name": "Asakusa Traditional Ryokan", "city": "Tokyo", "country": "Japan", "star_rating": 4, "price_per_night_usd": 180.00, "amenities": "WiFi,Hot Spring,Traditional Breakfast,Garden", "available_rooms": 5, "check_in_date": "2025-10-05", "check_out_date": "2025-10-20"},
    {"hotel_id": "CT-HT-009", "name": "Shinjuku Business Hotel", "city": "Tokyo", "country": "Japan", "star_rating": 3, "price_per_night_usd": 110.00, "amenities": "WiFi,Breakfast,Laundry", "available_rooms": 25, "check_in_date": "2025-10-05", "check_out_date": "2025-10-20"},
    {"hotel_id": "CT-HT-010", "name": "Roma Colosseum View", "city": "Rome", "country": "Italy", "star_rating": 4, "price_per_night_usd": 230.00, "amenities": "WiFi,Restaurant,Rooftop Terrace,Breakfast", "available_rooms": 12, "check_in_date": "2025-11-01", "check_out_date": "2025-11-15"},
    {"hotel_id": "CT-HT-011", "name": "Trastevere Boutique B&B", "city": "Rome", "country": "Italy", "star_rating": 3, "price_per_night_usd": 125.00, "amenities": "WiFi,Breakfast,Garden", "available_rooms": 9, "check_in_date": "2025-11-01", "check_out_date": "2025-11-15"},
    {"hotel_id": "CT-HT-012", "name": "Vatican Luxury Residence", "city": "Rome", "country": "Italy", "star_rating": 5, "price_per_night_usd": 410.00, "amenities": "WiFi,Pool,Spa,Restaurant,Concierge,Gym", "available_rooms": 4, "check_in_date": "2025-11-01", "check_out_date": "2025-11-15"},
    {"hotel_id": "CT-HT-013", "name": "Cancún Beachfront Resort", "city": "Cancún", "country": "Mexico", "star_rating": 5, "price_per_night_usd": 350.00, "amenities": "WiFi,Pool,Beach Access,Spa,All-Inclusive,Kids Club", "available_rooms": 20, "check_in_date": "2025-12-20", "check_out_date": "2026-01-05"},
    {"hotel_id": "CT-HT-014", "name": "Playa Del Sol Hotel", "city": "Cancún", "country": "Mexico", "star_rating": 4, "price_per_night_usd": 195.00, "amenities": "WiFi,Pool,Beach Access,Restaurant", "available_rooms": 16, "check_in_date": "2025-12-20", "check_out_date": "2026-01-05"},
    {"hotel_id": "CT-HT-015", "name": "Centro Cancún Budget Stay", "city": "Cancún", "country": "Mexico", "star_rating": 2, "price_per_night_usd": 72.00, "amenities": "WiFi,Breakfast,Parking", "available_rooms": 35, "check_in_date": "2025-12-20", "check_out_date": "2026-01-05"},
]


def search_hotels(
    city: Annotated[str, "Destination city name (e.g. 'Paris', 'Tokyo')"],
    check_in_date: Annotated[str, "Check-in date in YYYY-MM-DD format (optional)"] = "",
    check_out_date: Annotated[str, "Check-out date in YYYY-MM-DD format (optional)"] = "",
    max_price_per_night: Annotated[float, "Maximum price per night in USD (optional)"] = 0,
    min_star_rating: Annotated[int, "Minimum star rating 1-5 (optional)"] = 0,
) -> str:
    """Search Contoso Travel hotel inventory by city, dates, price, and star rating."""
    city_lower = city.strip().lower()

    results = [
        h for h in HOTELS
        if h["city"].lower() == city_lower
        and h["available_rooms"] > 0
    ]

    if check_in_date:
        results = [h for h in results if h["check_in_date"] <= check_in_date.strip() <= h["check_out_date"]]

    if max_price_per_night > 0:
        results = [h for h in results if h["price_per_night_usd"] <= max_price_per_night]

    if min_star_rating > 0:
        results = [h for h in results if h["star_rating"] >= min_star_rating]

    if not results:
        return f"No hotels found in {city}." + (
            " Try adjusting your budget or star rating filters." if max_price_per_night or min_star_rating else ""
        )

    # Calculate total cost if both dates provided
    nights = 0
    if check_in_date and check_out_date:
        from datetime import datetime
        try:
            d1 = datetime.strptime(check_in_date.strip(), "%Y-%m-%d")
            d2 = datetime.strptime(check_out_date.strip(), "%Y-%m-%d")
            nights = (d2 - d1).days
        except ValueError:
            pass

    lines = [f"Found {len(results)} hotel(s) in {city}:\n"]
    for h in results:
        total = f"  (Total: ${h['price_per_night_usd'] * nights:.0f} for {nights} nights)" if nights > 0 else ""
        lines.append(
            f"  {h['hotel_id']}  {'★' * h['star_rating']}  {h['name']}\n"
            f"        ${h['price_per_night_usd']:.0f}/night{total}\n"
            f"        Amenities: {h['amenities']}  |  {h['available_rooms']} rooms available"
        )
    return "\n".join(lines)


def get_hotel_details(
    hotel_id: Annotated[str, "Hotel ID (e.g. 'CT-HT-001')"],
) -> str:
    """Get full details for a specific hotel by its ID."""
    hotel_id_upper = hotel_id.strip().upper()
    hotel = next((h for h in HOTELS if h["hotel_id"] == hotel_id_upper), None)
    if not hotel:
        return f"No hotel found with ID {hotel_id}."
    return (
        f"Hotel {hotel['hotel_id']}: {hotel['name']}\n"
        f"  City:        {hotel['city']}, {hotel['country']}\n"
        f"  Stars:       {'★' * hotel['star_rating']}\n"
        f"  Price:       ${hotel['price_per_night_usd']:.2f}/night\n"
        f"  Amenities:   {hotel['amenities']}\n"
        f"  Available:   {hotel['available_rooms']} rooms\n"
        f"  Dates:       {hotel['check_in_date']} to {hotel['check_out_date']}"
    )
