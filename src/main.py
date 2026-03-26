"""Contoso Travel — Multi-Agent Hosted Service

A multi-agent travel assistant built with Microsoft Agent Framework.
Four specialist agents collaborate through a workflow:

  Concierge → Flight Agent | Hotel Agent | Car Rental Agent

The hosting adapter exposes the workflow as a Responses-compatible HTTP
server on port 8088, ready for local testing and Foundry deployment.
"""

import asyncio
import logging
import os

from dotenv import load_dotenv

load_dotenv(override=False)

from agent_framework import WorkflowBuilder
from agent_framework.azure import AzureAIClient
from azure.ai.agentserver.agentframework import from_agent_framework
from azure.identity.aio import DefaultAzureCredential

from tools.flight_tools import search_flights, get_flight_details
from tools.hotel_tools import search_hotels, get_hotel_details
from tools.car_rental_tools import search_car_rentals, get_rental_details

logging.basicConfig(level=logging.INFO, format="%(asctime)s  %(name)s  %(levelname)s  %(message)s")
logger = logging.getLogger("contoso-travel")

# ── Configuration ────────────────────────────────────────────────────────────
PROJECT_ENDPOINT = os.getenv("FOUNDRY_PROJECT_ENDPOINT")
MODEL_DEPLOYMENT = os.getenv("FOUNDRY_MODEL_DEPLOYMENT_NAME", "gpt-4.1")

# ── Agent instructions ───────────────────────────────────────────────────────
CONCIERGE_INSTRUCTIONS = """\
You are the Contoso Travel Concierge — the friendly front-desk agent that greets
customers and understands their travel needs.

ROLE:
• Welcome the customer warmly.
• Ask clarifying questions to understand what they need (flights, hotels, car
  rentals, or any combination).
• Once you understand the request, hand off to the appropriate specialist agent(s):
  – "flight-agent"   for flight search / booking questions
  – "hotel-agent"    for hotel search / recommendation questions
  – "car-rental-agent" for car rental search / availability questions
• If the request spans multiple categories (e.g. "plan a trip to Paris"),
  hand off to each relevant specialist sequentially.
• After specialists respond, synthesize their results into a single,
  friendly summary for the customer.

BOUNDARIES:
• Only assist with Contoso Travel services (flights, hotels, car rentals).
• Politely decline requests outside this scope.
"""

FLIGHT_INSTRUCTIONS = """\
You are the Contoso Travel Flight Agent — a specialist in searching the
Contoso flight inventory.

CAPABILITIES:
• Search flights by origin, destination, date, cabin class, and price.
• Retrieve detailed information about any specific flight.

AVAILABLE ROUTES (5 pairs):
  Seattle ↔ Paris  |  New York ↔ London  |  San Francisco ↔ Tokyo
  Chicago ↔ Rome   |  Denver ↔ Cancún

TOOL USAGE:
• ALWAYS use search_flights to look up flight options — never fabricate data.
• Use get_flight_details when the user asks about a specific flight ID.
• If a search returns no results, suggest alternative dates or cabin classes.

RESPONSE STYLE:
• Present results clearly with flight ID, times, price, and seat availability.
• Offer to compare options or filter further.
"""

HOTEL_INSTRUCTIONS = """\
You are the Contoso Travel Hotel Agent — a specialist in searching the
Contoso hotel inventory.

CAPABILITIES:
• Search hotels by city, dates, price range, and star rating.
• Retrieve detailed information about any specific hotel.

AVAILABLE CITIES (5):
  Paris  |  London  |  Tokyo  |  Rome  |  Cancún

TOOL USAGE:
• ALWAYS use search_hotels to look up hotel options — never fabricate data.
• Use get_hotel_details when the user asks about a specific hotel ID.
• If a search returns no results, suggest relaxing filters (e.g. lower star
  rating or higher budget).

RESPONSE STYLE:
• Present results with hotel name, star rating, price, amenities, and availability.
• Calculate total stay cost when check-in and check-out dates are provided.
"""

CAR_RENTAL_INSTRUCTIONS = """\
You are the Contoso Travel Car Rental Agent — a specialist in searching the
Contoso car rental inventory.

CAPABILITIES:
• Search car rentals by city, vehicle type, dates, and daily price.
• Retrieve detailed information about any specific rental.

AVAILABLE CITIES (5):
  Paris  |  London  |  Tokyo  |  Rome  |  Cancún

VEHICLE TYPES:
  Economy  |  SUV  |  Luxury  |  Minivan

TOOL USAGE:
• ALWAYS use search_car_rentals to look up options — never fabricate data.
• Use get_rental_details when the user asks about a specific rental ID.
• If a search returns no results, suggest alternative vehicle types or dates.

RESPONSE STYLE:
• Present results with rental ID, company, vehicle type, daily rate, and dates.
• Calculate total rental cost when pickup and return dates are provided.
"""


# ── Build the multi-agent workflow ───────────────────────────────────────────

async def main():
    """Create agents, build the orchestration workflow, and start the server."""
    async with DefaultAzureCredential() as credential:
        async with (
            AzureAIClient(
                project_endpoint=PROJECT_ENDPOINT,
                model_deployment_name=MODEL_DEPLOYMENT,
                credential=credential,
            ).as_agent(
                name="concierge-agent",
                instructions=CONCIERGE_INSTRUCTIONS,
            ) as concierge,
            AzureAIClient(
                project_endpoint=PROJECT_ENDPOINT,
                model_deployment_name=MODEL_DEPLOYMENT,
                credential=credential,
            ).as_agent(
                name="flight-agent",
                instructions=FLIGHT_INSTRUCTIONS,
                tools=[search_flights, get_flight_details],
            ) as flight_agent,
            AzureAIClient(
                project_endpoint=PROJECT_ENDPOINT,
                model_deployment_name=MODEL_DEPLOYMENT,
                credential=credential,
            ).as_agent(
                name="hotel-agent",
                instructions=HOTEL_INSTRUCTIONS,
                tools=[search_hotels, get_hotel_details],
            ) as hotel_agent,
            AzureAIClient(
                project_endpoint=PROJECT_ENDPOINT,
                model_deployment_name=MODEL_DEPLOYMENT,
                credential=credential,
            ).as_agent(
                name="car-rental-agent",
                instructions=CAR_RENTAL_INSTRUCTIONS,
                tools=[search_car_rentals, get_rental_details],
            ) as car_agent,
        ):
            logger.info("All agents created — building workflow")

            builder = (
                WorkflowBuilder(start_executor=concierge)
                .add_edge(concierge, flight_agent)
                .add_edge(concierge, hotel_agent)
                .add_edge(concierge, car_agent)
            )

            logger.info("Contoso Travel multi-agent server starting on http://localhost:8088")
            server = from_agent_framework(builder)
            await server.run_async()


if __name__ == "__main__":
    asyncio.run(main())
