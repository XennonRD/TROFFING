from collections import deque


class Memory:

    def __init__(self):
        self.prices = {}
        self.entry_price = {}

    def add(self, asset, price):

        if asset not in self.prices:
            self.prices[asset] = deque(maxlen=200)

        self.prices[asset].append(price)

    def get(self, asset):
        return list(self.prices.get(asset, []))

    def set_entry(self, asset, price):
        self.entry_price[asset] = price

    def get_entry(self, asset):
        return self.entry_price.get(asset, None)