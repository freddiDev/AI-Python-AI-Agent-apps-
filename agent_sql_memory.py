from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
from langchain.agents import create_agent
from langgraph.checkpoint.sqlite import SqliteSaver
import os
import requests

load_dotenv()

def get_weather(city: str):
    """This is a placeholder function. In a real implementation, this would call a weather API."""
    
    api_key = os.getenv("WEATHER_API_KEY")
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }
    response = requests.get(base_url, params=params)
    data = response.json()
    return data


def get_location():
    """This is a placeholder function. To get user current location, when user asks about it wheather."""
    response = requests.get("https://ipinfo.io/json", headers={"User-agent": "your-bot 0.1"})
    data = response.json()
    city = data.get("city", "Unknown location")
    country = data.get("country", "Unknown country")
    return f"{city}, {country}"


llm = ChatOpenAI(model="gpt-4o-mini")

prompt = """
    You are a helpful assistant that can provide weather information.

    If the user asks about the weather WITHOUT specifying a city:
    - First call get_location to find location
    - Then call get_weather using that location

    If the user provides a city:
    - Directly call get_weather
    Use your knowledge to determine which temperature unit is standard for the city (e.g., Celsius for most of the world, Fahrenheit for the US) and convert it to Celsius if necessary.
"""


with SqliteSaver.from_conn_string('checkpoint.db') as SqliteSaver:
    agent = create_agent(
        llm, 
        tools=[get_weather, get_location],
        system_prompt=prompt,
        checkpointer=SqliteSaver)


    if __name__ == "__main__":
        while True:
            
            user_prompt = input("Ask me: ")
            if user_prompt in ["exit", "quit","bye"]:
                break

            response = agent.invoke(
                {"messages": [{
                        "role": "user", 
                        "content": user_prompt
                    }]
                },
                {"configurable": {"thread_id": "1"}})

            print(response['messages'][-1].content)