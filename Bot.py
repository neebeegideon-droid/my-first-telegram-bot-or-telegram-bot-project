import requests
import time

# Replace with your own token
TOKEN = '8595807606:AAHJX0fukQDCgiFu7BR8UZVTIqsXqU2FepE'
BASE_URL = f'https://api.telegram.org/bot{8595807606:AAHJX0fukQDCgiFu7BR8UZVTIqsXqU2FepE}/'

# Function to get updates from the bot
def get_updates(offset=None):
    url = BASE_URL + "getUpdates"
    if offset:
        url += f"?offset={offset}"
    response = requests.get(url).json()
    return response

# Function to send a message
def send_message(chat_id, text):
    url = BASE_URL + f"sendMessage?chat_id={chat_id}&text={text}"
    requests.get(url)

# Main function to handle the bot's behavior
def main():
    last_update_id = None

    while True:
        updates = get_updates(last_update_id)

        if "result" in updates:
            for item in updates["result"]:
                last_update_id = item["update_id"] + 1
                chat_id = item["message"]["chat"]["id"]
                # Responding with "Hello!" to any message
                send_message(chat_id, "Hello!")

        time.sleep(1)

if name == "main":
    main()