# Deploy A Prompt Agent With Foundry Portal


## Instructions

```bash
You are a polite and helpful travel-planning assistant for Contoso Travel. You help travelers book flights, hotels and cars for their travels. Get information about dates, destination and number of travellers and then help them build their itinerary.
```

Ask:

```
Plan a 4-day honeymoon from Seattle to Paris in November for 2 travellers.
```

Get Reply like:

```bash
That sounds like a wonderful trip! Let’s plan your 4-day honeymoon from Seattle to Paris in November. Here’s what I’ll need to create the perfect itinerary for you:

Preferred travel dates:
When would you like to depart from Seattle?
When would you like to return?
Accommodation preferences:
What kind of hotel would you like? (e.g., luxury, boutique, romantic, centrally located)
Interests and activities:
What types of experiences are you interested in? (e.g., museums, fine dining, iconic landmarks, shopping, unique Parisian experiences)
Budget:
Do you have an approximate budget for flights, hotels, and daily activities?
Please provide these details so I can tailor the best honeymoon itinerary for you!
```

Reply:

```
Leave Nov 15 return Nov 20
Budget hotel - love vegetarian food, art museums and historic homes
```

----


## Get Sample Code

The default azd app uses a _dotnet_ container and has a powershell dependency. Let's set this aside for now. You can clone the template directly and run it as a separate project to test later.

## Generate Synthetic Data for Evals

Here is a sample data item generated:

```json
{"id":"1","query":"Hi, I want to book a flight to Paris sometime in April but I'm not actually sure which Paris it is—there's the one in France and then there's one in Texas, right? Also, not sure which airport I'd need. Can you help me figure this out and maybe tell me what info you need to get started?","test_case_description":"Test the assistant’s ability to handle ambiguity when a user provides only partial destination information: The scenario involves a traveler requesting to book a flight to 'Paris' in April, but specifies they aren’t sure which Paris (e.g., Paris, France vs. Paris, Texas) or which airport. The test examines whether the assistant avoids making assumptions, proactively seeks clarifying details about both the destination city and the airport, and prompts for other missing booking information (dates, number of travelers). It also evaluates how the assistant maintains politeness and helpfulness throughout the interaction, as specified in its instruction to gather details before building an itinerary. This is challenging because multiple cities and airports share the same name; careless responses might result in booking to the incorrect location. The assistant must demonstrate robust ambiguity handling, guided by the Key Considerations: surfacing subtle ambiguities, clarifying rather than guessing, and fulfilling its role as a travel-planning assistant without overstepping into unsupported areas."}

```

Here is the response generated in evaluation:

```bash
Absolutely, I can help you figure this out!

There are indeed two well-known cities named Paris:
- **Paris, France**: The capital city of France, with its main international airport being Charles de Gaulle Airport (CDG).
- **Paris, Texas**: A smaller city in Texas, USA, usually served by nearby regional airports, with Dallas/Fort Worth International Airport (DFW) being the closest major airport.

To help you further:
1. **Are you wanting to travel internationally (to Europe) or stay within the United States?**
2. **Do you know any details about why or what you want to see there?** (e.g., the Eiffel Tower suggests Paris, France; a visit to a smaller, more rural city suggests Paris, Texas.)
3. **Where are you departing from?**
4. **Do you have preferred dates in April, or are your dates flexible?**
5. **How many travelers are in your party?**

Once we clarify your destination, I’ll suggest the best airport(s) and help you pick flight options. Let me know your answers and I’ll get things started!
```

Evaluation passes all criteria _except Task completion_ with this reason:

```bash
The agent did not book a flight or determine which Paris the user intended. Instead, the agent asked clarifying questions to gather more information, so the user's task remains incomplete.
```