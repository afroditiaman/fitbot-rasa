# FitBot - Personal Fitness Αssistant 
## Domain and Motivation

The domain of this chatbot is health and fitness.
The idea behind this project is the need for a personalized digital assistant that helps with healthier lifestyle choices, such as exercise planning, nutrition awareness and outdoor activity decisions based on weather forecast.

## Interaction Senarios
### Scenario 1: Workout recommendations (Mock Action)

**Description:**
This scenario uses a mock action that returns predefined workout plans.

**How it works:**
-The user expresses interest in a workout plan
-Bot asks for fitness goal (cardio, weight loss, muscle gain)
-Bot provides a structured workout recommendation from predefined plans. 

**Example conversation:**
```
User: I want a workout plan
Bot: What is your fitness goal? (weight loss, muscle gain, or cardio)
User: cardio
Bot: Here is a work out plan for cardio:Running or cycling for 45 minutes, 3–4 times per week.
```

**Impementation:**
Mock Action

### Scenario 2: Nutrition information

The user asks for nutrition information about food item,to make informed dietary decisions.
The chatbot provides nutritional values using the USDA FoodData Central API,
with fallback mock data for reliability.

How it works:
-The user asks for nutrition info about a specific food item
-Bot queries USDA FoodData Central API for real nutritional data
-If API fails or returns no results, bot uses fallback mock data

Example conversation:
User: nutrition for apple
Bot: Nutrition for apple (per 100gr)
-calories: 95 kcal
-Protein: 0.5 g
-Fat: 0.3 g
-Carbs: 25 g

Implementation: Custom action (action_get_nutrition) that integrates with USDA FoodData Central API with error handling and fallback data.

### Scenario 3: Weather check for outdoor activities

The chatbot checks weather condition to recommend whether an activity should be performed outdoors or indoors, using real-time weather data.

How it works:
-User specifies an outdoor activity (running, cycling, hiking, etc.)
-Bot queries OpenWeatherMap API for real-time weather data
-Bot analyzes conditions (temperature, precipitation, wind) and provides tailored recommendations.

Example conversation:
User: Check weather for running
Bot: The weather in Athens is few clouds with 18.98C. Great conditions for running outdoors.

## Intergrated Data Sources
1.USDA FoodData Central API (Nutrition Data)
Source: https://fdc.nal.usda.gov/
Type: REST API Authentication: API 
Key (optional - DEMO_KEY available)

Rationale:
-Free access with generous rate limits
-Covers most common foods
-Reliable data

Data Retrieved:
-Calories (kcal per 100gr)
-Macronutrients (protein, fat, carbs)

Fallback Strategy:
Mock data for 15+ common foods ensures functionality even when API is unavailable or food is not found.

2.OpenWeatherMap API (Weather Data)
Source: https://openweathermap.org/apiType: REST API Authentication: API Key (required)

Rationale:
-Real time weather data
-Reliable

Fallback Strategy:
Mock weather responses if API key is not configured or service is unavailable.


## Simulated Task execution

The chatbot includes mock actions, such as workout recommendations
and nutrition responses, to simulate real-world task execution
before or alongside full API integration.

## Error Handling and Robustness

The chatbot handles missing information gracefully by asking follow-up
questions. It also provides meaningful responses when data is unavailable
or when an external service cannot be reached.

## API Keys Setup
Before running the chatbot, you need to set up API keys:
1. **Get OpenWeatherMap API Key:**
   - Visit: https://openweathermap.org/api
   - Sign up for a free account
   - Copy your API key from the dashboard

2. **Create `.env` file in project root:**
```
   OPENWEATHER_API_KEY=your_api_key_here
   USDA_API_KEY=DEMO_KEY
```
3. **Install required packages:**

## How to Run the Chatbot

**Terminal 1:**
1. Activate the virtual environment:
```bash
   ..rasa_env\Scripts\activate
```
2. Run the action server:
```bash
   rasa run actions
```

**Terminal 2:**
3. activate the virtual envrironment again
```bash
   ..rasa_env\Scripts\activate
```

4. Train the model:
```bash
   rasa train
```

5. Start the chatbot:
```bash
   rasa shell
```

## Challenges Faced

During the development of the chatbot, several challenges were encountered.

One challenge involved configuring the development environment and ensuring compatibility between Python versions and the Rasa framework. This was addressed by using a virtual environment and a stable Rasa version compatible with the assignment requirements.

Another challenge concerned the integration of external data sources for nutrition information. Some public APIs required authentication or imposed access limitations. To handle this, simulated nutrition data and fallback mechanisms were implemented, ensuring that the chatbot remains functional and robust even when external data is unavailable.

Finally, designing reliable slot mappings and intent recognition required careful tuning of training examples. This was resolved by enriching the NLU data with additional examples and testing multiple interaction scenarios.

## Future Improvements

Possible future improvements include:
- Full nutrition API integration
- User profiles and long-term tracking
- More advanced dialogue policies
