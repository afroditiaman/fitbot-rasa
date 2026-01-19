from typing import Any, Text, Dict, List
from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher
import requests


class ActionRecommendWorkout(Action):

    def name(self) -> Text:
        return "action_recommend_workout"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        goal = tracker.get_slot("fitness_goal")

        workouts = {
            "weight loss": "30 minutes cardio + 20 minutes full body workout, 4 times per week.",
            "muscle gain": "Strength training (upper/lower split), 5 times per week.",
            "cardio": "Running or cycling for 45 minutes, 3–4 times per week."
        }

        if goal and goal.lower() in workouts:
            dispatcher.utter_message(
                text=f"Here is a workout plan for {goal}: {workouts[goal.lower()]}"
            )
        else:
            dispatcher.utter_message(
                text="Please choose one goal: weight loss, muscle gain, or cardio."
            )

        return []
    
# Scenario 2: Nutrition Information
class ActionGetNutrition(Action):

    def name(self) -> Text:
        return "action_get_nutrition"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        food = tracker.get_slot("food_item")

        if not food:
            dispatcher.utter_message(
                text="Which food would you like nutrition information for?"
            )
            return []

        # --- Try USDA API first ---
        try:
            url = "https://api.nal.usda.gov/fdc/v1/foods/search"
            params = {
                "query": food,
                "pageSize": 5,  # Get more results
                "api_key": "DEMO_KEY",
                "dataType": ["Survey (FNDDS)", "Foundation"]  # reliable data
            }
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            foods_list = data.get("foods", [])

            if foods_list:
                fdc_food = foods_list[0]  # first result
                food_name = fdc_food.get("description", food)
                nutrients = fdc_food.get("foodNutrients", [])

                # Extract key nutrients
                calories = protein = fat = carbs = None
                for n in nutrients:
                    name = n.get("nutrientName", "").lower()
                    value = n.get("value")
                    if value is not None:
                        if "energy" in name and "kcal" in name:
                            calories = value
                        elif "protein" in name:
                            protein = value
                        elif "fat" in name and "total" in name:
                            fat = value
                        elif "carbohydrate" in name:
                            carbs = value

                # Send response if calories found
                if calories:
                    response_text = f"Nutrition info for {food_name} (per 100g):\n"
                    response_text += f"• Calories: {calories:.0f} kcal\n"
                    if protein is not None: response_text += f"• Protein: {protein:.1f}g\n"
                    if fat is not None: response_text += f"• Fat: {fat:.1f}g\n"
                    if carbs is not None: response_text += f"• Carbs: {carbs:.1f}g"
                    dispatcher.utter_message(text=response_text)
                    return []

        except Exception as e:
            # If API fails, silently fallback to mock
            pass

        # --- Fallback: mock data ---
        mock_nutrition = {
            "apple": {"calories": 95, "protein": 0.5, "fat": 0.3, "carbs": 25},
            "banana": {"calories": 105, "protein": 1.3, "fat": 0.3, "carbs": 27},
            "chicken breast": {"calories": 165, "protein": 31, "fat": 3.6, "carbs": 0},
            "chocolate": {"calories": 546, "protein": 7.9, "fat": 31, "carbs": 61},
            "pizza": {"calories": 266, "protein": 11, "fat": 10, "carbs": 33},
            "rice": {"calories": 130, "protein": 2.7, "fat": 0.3, "carbs": 28},
            "egg": {"calories": 155, "protein": 13, "fat": 11, "carbs": 1.1},
            "milk": {"calories": 42, "protein": 3.4, "fat": 1, "carbs": 5},
            "bread": {"calories": 265, "protein": 9, "fat": 3.2, "carbs": 49},
            "salmon": {"calories": 208, "protein": 20, "fat": 13, "carbs": 0},
            "orange": {"calories": 47, "protein": 0.9, "fat": 0.1, "carbs": 12},
            "pasta": {"calories": 131, "protein": 5, "fat": 1.1, "carbs": 25},
            "yogurt": {"calories": 59, "protein": 10, "fat": 0.4, "carbs": 3.6},
            "broccoli": {"calories": 55, "protein": 3.7, "fat": 0.6, "carbs": 11},
            "carrot": {"calories": 41, "protein": 0.9, "fat": 0.2, "carbs": 10}
        }

        data = mock_nutrition.get(food.lower())
        if data:
            response_text = f"Nutrition info for {food.title()} (per 100g):\n"
            response_text += f"• Calories: {data['calories']} kcal\n"
            response_text += f"• Protein: {data['protein']} g\n"
            response_text += f"• Fat: {data['fat']} g\n"
            response_text += f"• Carbs: {data['carbs']} g"
            dispatcher.utter_message(text=response_text)
        else:
            dispatcher.utter_message(
                text=f"Sorry, I couldn't find nutrition info for '{food}'. Try common foods like apple, banana, chicken, or rice."
            )

        return []
# Scenario 3: Weather Check for Outdoor Activities
class ActionCheckWeather(Action):

    def name(self) -> Text:
        return "action_check_weather"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any]
    ) -> List[Dict[Text, Any]]:

        activity = tracker.get_slot("activity")

        if not activity:
            dispatcher.utter_message(
                text="Which activity are you planning to do outdoors?"
            )
            return []

        API_KEY = "7573f74c6823ad3ac7ce9050eb835882"
        CITY = "Athens"  

        try:
            url = "https://api.openweathermap.org/data/2.5/weather"
            params = {
                "q": CITY,
                "appid": API_KEY,
                "units": "metric"
            }

            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()

            weather = data["weather"][0]["description"]
            temp = data["main"]["temp"]

            if "rain" in weather or "storm" in weather:
                dispatcher.utter_message(
                    text=f"It's currently {weather} and {temp}°C in {CITY}. Better to do {activity} indoors."
                )
            else:
                dispatcher.utter_message(
                    text=f"The weather in {CITY} is {weather} with {temp}°C. Great conditions for {activity} outdoors!"
                )

        except Exception:
            dispatcher.utter_message(
                text="Sorry, I couldn't fetch the weather right now. Please try again later."
            )

        return []
