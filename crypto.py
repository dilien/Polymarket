
import gzip
import json
from websockets.sync.client import connect
import requests
import time

def listen():
    try: 
        with connect("wss://ws-live-data.polymarket.com", ping_interval=4) as socket:
            print("connected!")

            subscription = {
                "action": "subscribe",
                "subscriptions": [
                    {
                    "topic": "crypto_prices",
                    "type": "*",
                    }
                ]
            }

            json_data = json.dumps(subscription)

            socket.send(json_data)

            with open("btc_price_history/history.json.gz", "ab") as file:
                while True:
                    data = socket.recv(timeout=1)
                    print(data)
                    if len(data) < 5:
                        continue
                    real_data = json.loads(data)
                    if real_data["payload"]["symbol"] == "btcusdt":
                        new_data = {}
                        new_data["time"] = real_data["payload"]["timestamp"]
                        new_data["value"] = real_data["payload"]["value"]
                        new_json = json.dumps(new_data) + "\n"
                        compressed = gzip.compress(new_json.encode("utf-8"), compresslevel=9)
                        file.write(compressed)
                        file.flush() 
    except Exception as E:
        print(E)
    except KeyboardInterrupt:
        print("interrupted!")
                
while True:
    listen()