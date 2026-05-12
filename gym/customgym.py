import gzip
import json
from pathlib import Path
import random
from gymnasium.utils.env_checker import check_env
import gymnasium as gym
import numpy as np
from gymnasium import spaces
from stable_baselines3 import A2C, PPO

from state import State

Data = '''{"market":"0x4e8d49fb79d341d35f4a2519fa7ad63d513a921af2c30f09ecbdf2b3094b8349", "asset_id":"70685803417314244884066542198940523244962297725498220505510499097304977803319", "bids":[{"price":"0.01", "size":"10397.31"}, {"price":"0.02", "size":"720.44"}, {"price":"0.03", "size":"481.69"}, {"price":"0.04", "size":"326.55"}, {"price":"0.05", "size":"345"}, {"price":"0.06", "size":"174.8"}, {"price":"0.07", "size":"103.87"}, {"price":"0.08", "size":"68.9"}, {"price":"0.09", "size":"99.55"}, {"price":"0.1", "size":"45"}, {"price":"0.11", "size":"155.79"}, {"price":"0.12", "size":"34.1"}, {"price":"0.13", "size":"31.8"}, {"price":"0.14", "size":"29.9"}, {"price":"0.15", "size":"39.2"}, {"price":"0.16", "size":"126.8"}, {"price":"0.17", "size":"31.5"}, {"price":"0.18", "size":"24.4"}, {"price":"0.19", "size":"23.4"}, {"price":"0.2", "size":"47.5"}, {"price":"0.21", "size":"121.7"}, {"price":"0.22", "size":"21"}, {"price":"0.23", "size":"20.3"}, {"price":"0.24", "size":"19.7"}, {"price":"0.25", "size":"73.03"}, {"price":"0.26", "size":"118.7"}, {"price":"0.27", "size":"18.3"}, {"price":"0.28", "size":"17.89"}, {"price":"0.29", "size":"17.5"}, {"price":"0.3", "size":"17.1"}, {"price":"0.31", "size":"83.99"}, {"price":"0.32", "size":"29.5"}, {"price":"0.33", "size":"16.3"}, {"price":"0.34", "size":"16"}, {"price":"0.35", "size":"93.12"}, {"price":"0.36", "size":"120.6"}, {"price":"0.37", "size":"15.4"}, {"price":"0.38", "size":"15.3"}, {"price":"0.39", "size":"15.1"}, {"price":"0.4", "size":"15"}, {"price":"0.41", "size":"114.9"}, {"price":"0.42", "size":"29.8"}, {"price":"0.43", "size":"14.7"}, {"price":"0.44", "size":"14.6"}, {"price":"0.45", "size":"44.58"}, {"price":"0.46", "size":"114.5"}, {"price":"0.47", "size":"14.5"}, {"price":"0.48", "size":"14.4"}, {"price":"0.49", "size":"19.4"}, {"price":"0.5", "size":"19.4"}, {"price":"0.51", "size":"119.4"}, {"price":"0.52", "size":"19.4"}, {"price":"0.53", "size":"14.5"}, {"price":"0.54", "size":"14.5"}, {"price":"0.55", "size":"19.5"}, {"price":"0.56", "size":"119.6"}, {"price":"0.57", "size":"24.7"}, {"price":"0.58", "size":"30.14"}, {"price":"0.59", "size":"19.9"}, {"price":"0.6", "size":"25"}, {"price":"0.61", "size":"128.1"}, {"price":"0.62", "size":"20.3"}, {"price":"0.63", "size":"20.4"}, {"price":"0.64", "size":"20.6"}, {"price":"0.65", "size":"20.8"}, {"price":"0.66", "size":"126"}, {"price":"0.67", "size":"76.3"}, {"price":"0.68", "size":"42.02"}, {"price":"0.69", "size":"93.87"}, {"price":"0.7", "size":"27.1"}, {"price":"0.71", "size":"127.5"}, {"price":"0.72", "size":"74.89"}, {"price":"0.73", "size":"23.3"}, {"price":"0.74", "size":"97.66"}, {"price":"0.75", "size":"38.4"}, {"price":"0.76", "size":"292.1"}, {"price":"0.77", "size":"287.3"}, {"price":"0.78", "size":"152.02"}, {"price":"0.79", "size":"232.32"}, {"price":"0.8", "size":"83.83"}, {"price":"0.81", "size":"250.19"}, {"price":"0.82", "size":"279.4"}, {"price":"0.83", "size":"31.52"}, {"price":"0.84", "size":"79.72"}, {"price":"0.85", "size":"205.72"}, {"price":"0.86", "size":"350.9"}, {"price":"0.87", "size":"126.35"}, {"price":"0.88", "size":"59.1"}, {"price":"0.89", "size":"35"}, {"price":"0.9", "size":"40"}, {"price":"0.91", "size":"40.15"}, {"price":"0.92", "size":"61"}], "asks":[{"price":"0.99", "size":"5162.51"}, {"price":"0.98", "size":"675.14"}, {"price":"0.97", "size":"478"}, {"price":"0.96", "size":"309.13"}, {"price":"0.94", "size":"20"}, {"price":"0.93", "size":"22.73"}], "hash":"2bbc7b95f30c78ba97a8079d4a842e1b76e7e922", "timestamp":"1778325540842", "event_type":"book"}
{"market":"0x4e8d49fb79d341d35f4a2519fa7ad63d513a921af2c30f09ecbdf2b3094b8349", "asset_id":"78764535451430053366947312927007975061656352062658883141844419194643119431166", "bids":[{"price":"0.01", "size":"5162.51"}, {"price":"0.02", "size":"675.14"}, {"price":"0.03", "size":"478"}, {"price":"0.04", "size":"309.13"}, {"price":"0.06", "size":"20"}, {"price":"0.07", "size":"22.73"}], "asks":[{"price":"0.99", "size":"10397.31"}, {"price":"0.98", "size":"720.44"}, {"price":"0.97", "size":"481.69"}, {"price":"0.96", "size":"326.55"}, {"price":"0.95", "size":"345"}, {"price":"0.94", "size":"174.8"}, {"price":"0.93", "size":"103.87"}, {"price":"0.92", "size":"68.9"}, {"price":"0.91", "size":"99.55"}, {"price":"0.9", "size":"45"}, {"price":"0.89", "size":"155.79"}, {"price":"0.88", "size":"34.1"}, {"price":"0.87", "size":"31.8"}, {"price":"0.86", "size":"29.9"}, {"price":"0.85", "size":"39.2"}, {"price":"0.84", "size":"126.8"}, {"price":"0.83", "size":"31.5"}, {"price":"0.82", "size":"24.4"}, {"price":"0.81", "size":"23.4"}, {"price":"0.8", "size":"47.5"}, {"price":"0.79", "size":"121.7"}, {"price":"0.78", "size":"21"}, {"price":"0.77", "size":"20.3"}, {"price":"0.76", "size":"19.7"}, {"price":"0.75", "size":"73.03"}, {"price":"0.74", "size":"118.7"}, {"price":"0.73", "size":"18.3"}, {"price":"0.72", "size":"17.89"}, {"price":"0.71", "size":"17.5"}, {"price":"0.7", "size":"17.1"}, {"price":"0.69", "size":"83.99"}, {"price":"0.68", "size":"29.5"}, {"price":"0.67", "size":"16.3"}, {"price":"0.66", "size":"16"}, {"price":"0.65", "size":"93.12"}, {"price":"0.64", "size":"120.6"}, {"price":"0.63", "size":"15.4"}, {"price":"0.62", "size":"15.3"}, {"price":"0.61", "size":"15.1"}, {"price":"0.6", "size":"15"}, {"price":"0.59", "size":"114.9"}, {"price":"0.58", "size":"29.8"}, {"price":"0.57", "size":"14.7"}, {"price":"0.56", "size":"14.6"}, {"price":"0.55", "size":"44.58"}, {"price":"0.54", "size":"114.5"}, {"price":"0.53", "size":"14.5"}, {"price":"0.52", "size":"14.4"}, {"price":"0.51", "size":"19.4"}, {"price":"0.5", "size":"19.4"}, {"price":"0.49", "size":"119.4"}, {"price":"0.48", "size":"19.4"}, {"price":"0.47", "size":"14.5"}, {"price":"0.46", "size":"14.5"}, {"price":"0.45", "size":"19.5"}, {"price":"0.44", "size":"119.6"}, {"price":"0.43", "size":"24.7"}, {"price":"0.42", "size":"30.14"}, {"price":"0.41", "size":"19.9"}, {"price":"0.4", "size":"25"}, {"price":"0.39", "size":"128.1"}, {"price":"0.38", "size":"20.3"}, {"price":"0.37", "size":"20.4"}, {"price":"0.36", "size":"20.6"}, {"price":"0.35", "size":"20.8"}, {"price":"0.34", "size":"126"}, {"price":"0.33", "size":"76.3"}, {"price":"0.32", "size":"42.02"}, {"price":"0.31", "size":"93.87"}, {"price":"0.3", "size":"27.1"}, {"price":"0.29", "size":"127.5"}, {"price":"0.28", "size":"74.89"}, {"price":"0.27", "size":"23.3"}, {"price":"0.26", "size":"97.66"}, {"price":"0.25", "size":"38.4"}, {"price":"0.24", "size":"292.1"}, {"price":"0.23", "size":"287.3"}, {"price":"0.22", "size":"152.02"}, {"price":"0.21", "size":"232.32"}, {"price":"0.2", "size":"83.83"}, {"price":"0.19", "size":"250.19"}, {"price":"0.18", "size":"279.4"}, {"price":"0.17", "size":"31.52"}, {"price":"0.16", "size":"79.72"}, {"price":"0.15", "size":"205.72"}, {"price":"0.14", "size":"350.9"}, {"price":"0.13", "size":"126.35"}, {"price":"0.12", "size":"59.1"}, {"price":"0.11", "size":"35"}, {"price":"0.1", "size":"40"}, {"price":"0.09", "size":"40.15"}, {"price":"0.08", "size":"61"}], "hash":"a456133f5d77d033caff4a5fa6743f9b134895d0", "timestamp":"1778325540842", "event_type":"book"}'''

class CustomEnv(gym.Env):
    """Custom Environment that follows gym interface."""

    states: list[State] = []
    state_id: int = -1
    state: State = None
    def __init__(self):
        super().__init__()

        self.action_space = spaces.Box(low=0, high=1, shape=(2,), dtype=np.float32)


        self.file_name = "btc-updown-5m-1778325000.json"
        self.file_data = []

        #For each book, shape is the price, and negtated to show diff between buy/sell
        book_space = spaces.Box(low=-100000000, high=100000000, shape=(99,), dtype=np.float32)

        observation_space = spaces.Dict({
            "book_yes": book_space,
            "book_no": book_space,
            "time_left": spaces.Box(low=0, high=300000, shape=(1, ), dtype=np.float32),
            "my_tokens": spaces.Box(low=0, high=1, shape=(2,), dtype=np.float32),
        })
        self.observation_space = observation_space

        self.y_tokens = 0
        self.n_tokens = 0
        self.previous_books = None

    def _get_observation(self, state:State):
        observation = {
            "book_yes":self.state.books[0],
            "book_no":self.state.books[1],
            "time_left":np.array([state.time_left], dtype=np.float32),
            "my_tokens":np.array([self.y_tokens, self.n_tokens], dtype=np.float32),
        }
        return observation
    
    def _get_info(self):
        return {
        }

    def step(self, action):
        self.tokens = [action[0], action[1]]
        
        try_next = self.increment_state()
        assert try_next #should always be a next one 

        reward = 0

        prev_state = self.states[self.state_id - 1]
            
        #If held tokens go up in price, Reward.
        #IF held tokens go down in price, Punish!!
        #Will sell/buy reward be needed (?)

        reward = 0
        for token in range(0, 2):
            if prev_state.prices[token][1] != self.state.prices[token][1]:
                c = self.state.prices[token][1] - prev_state.prices[token][1]
                reward += c * self.tokens[token] * 100


        #return observation, reward, terminated, truncated, info

        observation = self._get_observation(self.state)
        info = self._get_info()

        terminated = self.state_id == len(self.states) - 1

        return observation, reward, terminated, False, info

    def reset(self, seed=None, options=None):
        self.y_tokens = 0
        self.n_tokens = 0
        self.previous_books = None

        number = 1778325600
        random.seed(seed)
        number += int(round(random.random() * 0) * 300)
        self.file_data = []
        self.read_file("btc-updown-5m-" + str(number) + ".json")

        #return observation, info
        observation = self._get_observation(self.state)      
        info = self._get_info()


        super().reset(seed = seed)
        print("simulation loaded... States:", len(self.states))
        return observation, info

    def render(self):
        pass

    def close(self):
        pass

    def read_file(self, name):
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
            self.states = []
            for i in range(0, len(raw_books)-1, 1):
                raw_a = raw_books[i]
                raw_b = raw_books[i+1]
                if raw_a["asset_id"] == raw_b["asset_id"] or raw_a["timestamp"] != raw_b["timestamp"]:
                    continue
                
                state = State(raw_a, raw_b)
                self.states.append(state)

            self.state_id = -1
            self.increment_state()

    def read_next_file(self):
        name = self.file_name.split(".")[0]
        name_2 = name.split("-")
        name_2[3] = str(int(name_2[3]) + 300)
        name = "-".join(name_2) + ".json"
        path = Path("price_history") / name
        if path.exists():
            with open(path, "r") as f:
                content = f.read()
                self.file_data = content.split("\n")
                return
        path = path / ".gz"
        if path.exists():
            with open(path, "rb") as f:
                content = f.read()
                content2 = gzip.decompress(content)
                self.file_data = content2.split("\n")
                return
        else:
            pass #no more simulation data...
    
    def increment_state(self) -> bool:
        self.state_id += 1
        if self.state_id >= len(self.states):
            return False
        self.state = self.states[self.state_id]
        return True

    def OLD_get_next_step(self):
        #if len(self.file_data) == 0:
        #    self.read_next_file()
        
        dtype = "NONE"
        while dtype != "book":
            if len(self.file_data) == 0:
                return False, False, False
            d= self.file_data.pop()
            try:
                data = json.loads(d)
                dtype = data["event_type"]
            except json.decoder.JSONDecodeError:
                pass
        
        data2 = json.loads(self.file_data.pop())

        arr1 = self.parse_book(data)
        arr2 = self.parse_book(data2)

        time_left = 300 - (int(data["timestamp"]) % 300)

        return arr1, arr2, time_left

env = CustomEnv()
check_env(env)

model = PPO("MultiInputPolicy", env, verbose=1)
model.learn(total_timesteps=100_000)

vec_env = model.get_env()
obs = vec_env.reset()
for i in range(1000):
    action, _state = model.predict(obs, deterministic=True)
    obs, reward, done, info = vec_env.step(action)
    vec_env.render("rgb")