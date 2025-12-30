import google.generativeai as genai
import streamlit as st
from dotenv import load_dotenv
import os

# Load environment variables from the .env file
load_dotenv()

# Get the API key from the environment
gemini_api_key = os.getenv("API_KEY")

# Configure the Gemini API
genai.configure(api_key=gemini_api_key)

# Initialize the Gemini model
model = genai.GenerativeModel("gemini-pro")
print("Model connected...")

def generate_travel_plan(model_name, user_preferences):
    model = genai.GenerativeModel(model_name)
    response = model.generate_content(user_preferences)
    return response.text

def main():
    st.title("AI-Powered Virtual Travel Guide")

    model_name = "gemini-2.5-flash"

    destination = st.text_input("Enter your destination:")
    activities = st.text_input("What activities are you interested in? (e.g., sightseeing, hiking, beach):")
    budget = st.text_input("What is your budget range? (e.g., $500 - $1000):")
    duration = st.text_input("How long do you plan to stay?")
    type_of_trip = st.selectbox("Type of trip", ["Adventure", "Relaxation", "Cultural", "Family", "Solo"])

    if st.button("Generate Itinerary"):
        if destination and activities and budget and duration:
            with st.spinner("Generating your travel plan..."):

                # 🔥 ONLY PROMPT UPDATED (MAIN ATTRACTIONS + LONG DAY-WISE TEXT)
                user_preferences = f"""
You are an AI travel planner.

Generate a DETAILED travel itinerary focusing on MAIN ATTRACTIONS.

STRICT RULES:

DAY-WISE PLAN:
- Use Day 1, Day 2, Day 3 format
- Write in PARAGRAPH form (NO bullet points)
- Each day must have 5–6 full lines
- Focus on major attractions and experiences
- Naturally describe morning, afternoon, and evening flow
- Keep language friendly and simple
- Do NOT write historical essays
- Do NOT add extra sections between days

TIPS SECTION:
- Add a Tips section at the end
- Minimum 5 tips
- Each tip must be 2–3 lines
- Tips should be practical (transport, safety, timing, budget)

Details:
Destination: {destination}
Activities: {activities}
Duration: {duration}
Type of trip: {type_of_trip}

Output format (FOLLOW EXACTLY):

Day 1:
<paragraph>

Day 2:
<paragraph>

Day 3:
<paragraph>

Tips:
1. <tip>
2. <tip>
3. <tip>
4. <tip>
5. <tip>
"""

                try:
                    response = generate_travel_plan(model_name, user_preferences)
                    st.success("Travel Itinerary Generated!")
                    st.write(response)
                except Exception as e:
                    st.error("An error occurred. Please try again.")
                    st.write(e)
        else:
            st.warning("Please fill in all the required fields.")

if __name__ == "__main__":
    main()
