import numpy as np
import numpy.typing as npt

Array3D = npt.NDArray[np.float64]
Array2D = npt.NDArray[np.float64]
Array1D = npt.NDArray[np.float64]

class State:

    books: Array2D
    time_left: float
    prices: Array2D #derived from books

    def __init__(self, book_a, book_b):
        """
        Takes two books in dictionary format, converts into a state object
        """
        assert book_a["asset_id"] != book_b["asset_id"] and book_a["timestamp"] == book_b["timestamp"]

        a = self.parse_book(book_a)
        b = self.parse_book(book_b)
            
        c = np.column_stack((a, b))
        self.books = c
        self.time_left = 300000 - (book_a["timestamp"] % 300000)

        self.derive_prices()

    def parse_book(self, book):
        """
        Converts a book dictionary into a cumulative 99 length array, with + for bids and - for asks
        """
        arr_bids = np.zeros((99), dtype=np.float32)

        for entry in book["bids"]:
            index = int(float(entry["price"]) * 100)
            arr_bids[index-1] = float(entry["size"])

        arr_asks = np.zeros((99), dtype=np.float32)

        for entry in book["asks"]:
            index = int(float(entry["price"]) * 100)
            arr_asks[index-1] = -float(entry["size"])

        arr_cum = np.cumsum(arr_bids) + np.flip(np.cumsum(arr_asks))
        arr_asks_cum = np.cumsum(arr_asks)
        arr_bids_cum = np.flip(np.cumsum(np.flip(arr_bids)))

        total = arr_asks_cum + arr_bids_cum

        return total
    
    def convert_to_price(self, book_arr):
        """
        Converts a book price into two numbers, one for min_buy and max_sell
        """
        max_sell = 0
        min_buy = 0
        for i in range(0, 99):
            if book_arr[i] > 0:
                max_sell = max(max_sell, i)
            if book_arr[i] < 0:
                min_buy = min(min_buy, i)

        return min_buy, max_sell
    
    def derive_prices(self):
        b_1, s_1 = self.convert_to_price(self.books[0])
        b_2, s_2 = self.convert_to_price(self.books[1])
        self.prices = np.array([[b_1, s_1], [b_2, s_2]])

