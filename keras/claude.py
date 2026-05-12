import json
from pathlib import Path
import sys
import numpy as np
from state import State
from sklearn.preprocessing import StandardScaler

peak_tolerance = 0.05

def get_states(name):
    with open(Path("price_history") / name, "r") as f:
        content = f.read()
        a = content.split("\n")
        
        raw_books = []
        for d in a:
            try:
                data = json.loads(d)
                if isinstance(data, list):
                    data = data[0]
                if data["event_type"] == "book":
                    raw_books.append(data)
            except json.decoder.JSONDecodeError:
                pass
            
        raw_books = sorted(raw_books, key=lambda x: int(x["timestamp"]))
        #turn this into a (99, 2) array per state, and then list future states as an array
        states:list[State] = []
        for i in range(0, len(raw_books)-1, 1):
            raw_a = raw_books[i]
            raw_b = raw_books[i+1]
            if raw_a["asset_id"] == raw_b["asset_id"] or raw_a["timestamp"] != raw_b["timestamp"]:
                continue
                
            state = State(raw_a, raw_b)
            states.append(state)
        
        flat_price = []
        for i in range(0, len(states)):
            price = states[i].prices[0][1]
            flat_price.append(price)

        increase = []
        for i in range(0, len(states)):
            future = min(i + 20, len(states)-1)
            higher = flat_price[i] < flat_price[future]
            #log = np.log(price[future] / price[i])
            increase.append(1 if higher else 0)

        flat_books = []
        for state in states:
            flat_books.append(state.books)

        return flat_books, increase

data = ["btc-updown-5m-1778325300.json", "btc-updown-5m-1778325600.json", "btc-updown-5m-1778325900.json", "btc-updown-5m-1778326200.json", "btc-updown-5m-1778326500.json", "btc-updown-5m-1778326800.json", "btc-updown-5m-1778327100.json", "btc-updown-5m-1778327400.json", "btc-updown-5m-1778327700.json"]

x_train = []
y_train = []
for d in data:
    x, y = get_states(d)
    x_train += x
    y_train += y

x_train = np.array(x_train)
y_train = np.array(y_train)

print(np.mean(y_train))

print(x_train.shape)
print(y_train.shape)

print(y_train[0:100])

combined = np.vstack([x_train[:, 0], x_train[:, 1]]) 

scaler = StandardScaler()
scaler.fit(combined)

# Then apply to each separately
x_train[:, 0] = scaler.transform(x_train[:, 0])
x_train[:, 1] = scaler.transform(x_train[:, 1])

split = int(len(x_train) * 0.8)

x_test = x_train[split:]
x_train = x_train[:split]

y_test = y_train[split:]
y_train = y_train[:split]

#print(x_train[0])

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout, Flatten

model = Sequential([
    Flatten(input_shape=(2, 99)),

    Dense(64, activation="relu"),
    Dropout(0.2),

    Dense(32, activation="relu"),

    Dense(1, activation="sigmoid")
])

print(x_train.shape)

model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
model.fit(x_train, y_train, epochs=50, batch_size=32,
    validation_data=(x_test, y_test))