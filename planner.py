# --------------------------------
# TRAVEL ITINERARY GENERATOR
# --------------------------------

def generate_itinerary(city_data, days):

    places = city_data["places"]

    itinerary = []

    for i in range(days):

        place = places[i % len(places)]

        itinerary.append(place)

    return itinerary


# --------------------------------
# TRAVEL BUDGET CALCULATOR
# --------------------------------

def calculate_budget(city_data, days, budget, style):

    hotel = city_data["hotel_cost_per_day"] * days

    food = city_data["food_cost_per_day"] * days

    transport = city_data["transport_cost_per_day"] * days

    activities = city_data["activity_cost_per_day"] * days

    # Travel style adjustments

    if style == "Budget":

        food *= 0.8
        transport *= 0.8
        activities *= 0.7

    elif style == "Balanced":

        food *= 1.0
        transport *= 1.0
        activities *= 1.0

    elif style == "Luxury":

        hotel *= 1.8
        food *= 1.5
        transport *= 1.5
        activities *= 1.5

    total = hotel + food + transport + activities

    remaining = budget - total

    return {

        "Hotel Expense": hotel,

        "Food Expense": food,

        "Transport Expense": transport,

        "Activities Expense": activities,

        "Total Estimated Cost": total,

        "Remaining Budget": remaining

    }