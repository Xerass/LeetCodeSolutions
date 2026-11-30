class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.n = n
        self.discount = discount
        #mapping of product to price
        self.price = dict(zip(products, prices))
        self.count = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        #what it should do: add 1 to counter each call is one customer, work out a subtotal
        #calculated by amount[j] * price[product[j]]
        #counter % n == 0, customer gets a discount so subtotal = subtotal * (100 - discount) / 100
        #else just give it back as is
        self.count += 1
        subtotal = sum(self.price[product] * amount for product,amount  in zip(product, amount))
        if self.count % self.n == 0:
            subtotal = subtotal * (100 - self.discount) / 100
        return subtotal
# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)
