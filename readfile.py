import gzip

#FILE = "btc_price_history/history"
FILE = "price_history/btc-updown-5m-1778333400"

with open(FILE + ".json.gz", "rb") as f:
    compressed = f.read()

print("compressing...")
json_string = gzip.decompress(compressed).decode("utf-8")

jsons = json_string.split("\n")

print(jsons[-1])

print(len(jsons))