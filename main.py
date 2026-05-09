
import gzip
import json
from websockets.sync.client import connect
import requests
import time


def listen():
    try:
        latest = (time.time() // 300) * 300
        latest = str(int(latest))
        SLUG = "btc-updown-5m-" + latest

        response = requests.get(
            "https://gamma-api.polymarket.com/markets/slug/" + SLUG
        )

        print("listening to ", SLUG)

        market = response.json()
        tokens = []
        for token in json.loads(market["clobTokenIds"]):
            if len(token) < 10:
                continue
            tokens.append(token)

        with connect("wss://ws-subscriptions-clob.polymarket.com/ws/market", ping_interval=8) as socket:

            subscription = {
            "assets_ids": tokens,
            "type": "market",
            "custom_feature_enabled": True
            }

            json_data = json.dumps(subscription)

            socket.send(json_data)


            with open("price_history/" + SLUG + ".json.gz", "ab") as file:

                data = socket.recv(timeout=1) 
                real_data = json.loads(data)
                remove = ['"market":"' + real_data[0]["market"] + '",' ,  '"asset_id":"' + tokens[0] + '",', '"asset_id":"' + tokens[1] + '",']
                compressed = gzip.compress(data.encode("utf-8"), compresslevel=9)
                file.write(compressed)
                while True:
                    data:str = socket.recv(timeout=1) + "\n"
                    for rem in remove:
                        data = data.replace(rem, "")
                    compressed = gzip.compress(data.encode("utf-8"), compresslevel=9)
                    file.write(compressed)

    except TimeoutError:
        pass
    except KeyboardInterrupt:
        print("interrupted!")
    except Exception as e:
        print("Exception ", e)
    
while True:
    listen()