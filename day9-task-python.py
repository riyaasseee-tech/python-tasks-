
import statistics

sales = [100, 120, 110, 130, 540]

mean_value = statistics.mean(sales)
median_value = statistics.median(sales)

print("Mean: {:.2f}".format(mean_value))
print("Median: {:.2f}".format(median_value))




def clean_cities(names):
    result = []

    for name in names:
        name = name.strip()

        if name:
            result.append(name.title())

    return result



from cleaner import clean_cities

names = [" chennai ", "DELHI", " ", "new delhi"]

cleaned_names = clean_cities(names)

print(cleaned_names)


def calculate_totals(sales):
    totals = {}

    for store, amount in sales:
        totals[store] = totals.get(store, 0) + amount

    return totals


def find_top_store(totals):
    return sorted(totals.items(), key=lambda x: (-x[1], x[0]))[0]


from reports.totals import calculate_totals
from reports.ranking import find_top_store

sales = [("B", 500), ("A", 300), ("B", -150), ("A", 50)]

totals = calculate_totals(sales)

store, amount = find_top_store(totals)

print("Top store:", store)
print("Net sales:", amount)




class Product:
    def __init__(self, name, stock):
        self.name = name
        self.stock = stock

    def sell(self, quantity):
        if quantity <= 0 or quantity > self.stock:
            return False

        self.stock -= quantity
        return True


pen = Product("Pen", 10)
book = Product("Book", 5)

products = {
    "Pen": pen,
    "Book": book
}

requests = [("Pen", 6), ("Book", 7), ("Pen", 5), ("Book", 2)]

rejected = []

for i, (name, quantity) in enumerate(requests, start=1):
    if not products[name].sell(quantity):
        rejected.append(i)

print("Rejected:", rejected)
print("Pen:", pen.stock, "Book:", book.stock)



class MovingAverage:
    def __init__(self, k):
        if k <= 0:
            raise ValueError("Window size must be positive")

        self.k = k
        self.readings = []
        self.total = 0

    def add(self, value):
        self.readings.append(value)
        self.total += value

        if len(self.readings) > self.k:
            removed = self.readings.pop(0)
            self.total -= removed

        return self.total / len(self.readings)


k = 3
readings = [4, 8, 3, 10, 2]

obj = MovingAverage(k)

result = []

for value in readings:
    result.append("{:.2f}".format(obj.add(value)))

print(result)





class DeviceLog:
    def __init__(self, ids):
        self.ids = ids

    def longest_unique(self):
        seen = {}
        start = 0
        maximum = 0

        for i, device in enumerate(self.ids):
            if device in seen and seen[device] >= start:
                start = seen[device] + 1

            seen[device] = i

            maximum = max(maximum, i - start + 1)

        return maximum


ids = ["A", "B", "C", "B", "D", "A", "D"]

obj = DeviceLog(ids)

print(obj.longest_unique())
