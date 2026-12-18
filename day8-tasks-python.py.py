for attempt in range(3):
    filename = input("Enter file name: ")
    try:
        with open(filename, "r") as file:
            lines = file.readlines()
        count = 0
        for line in lines:
            if line.strip():
                count += 1
        print("Rows:", count)
        break
    except FileNotFoundError:
        print("File not found")
else:
    print("Limit reached")


    try:
    with open("sales.csv", "r") as file:
        data = file.readline().strip().split(",")
        amount = float(data[0])
        items = int(data[1])
        price = amount / items
except FileNotFoundError:
    print("File not found")
except ValueError:
    print("Invalid numbers")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("Price: {:.2f}".format(price))



with open("marks.csv", "r") as file:
    lines = file.readlines()

for line in lines:
    data = line.strip().split(",")

    name = data[0]

    try:
        if len(data) != 6:
            raise ValueError

        marks = []

        for value in data[1:]:
            mark = int(value)

            if mark < 0 or mark > 100:
                raise ValueError

            marks.append(mark)

        average = sum(marks) / 5

        print("{}: {:.1f}".format(name, average))

    except ValueError:
        print(name + ": Invalid marks")




class RangeError(Exception):
    pass


text_count = 0
range_count = 0
valid = []

with open("sensor.txt", "r") as file:
    lines = file.readlines()

for line in lines:
    try:
        temperature = float(line.strip())

        if temperature < -40 or temperature > 125:
            raise RangeError

        valid.append(temperature)

    except ValueError:
        text_count += 1

    except RangeError:
        range_count += 1

with open("clean.txt", "w") as file:
    for temperature in valid:
        file.write(str(temperature) + "\n")

print("Text={}, Range={}".format(text_count, range_count))



import json

def read_sales():
    with open("sales.json", "r") as file:
        data = json.load(file)

    return sum(data)


try:
    total = read_sales()
    print("Total:", total)

except FileNotFoundError:
    print("File not found")

except json.JSONDecodeError:
    print("Invalid JSON")

finally:
    print("Done")




total = 0
rejected = 0

with open("values.txt", "r") as file:
    lines = file.readlines()

with open("errors.log", "a") as log:
    for line_number, line in enumerate(lines, start=1):
        try:
            value = int(line.strip())
            total += value

        except ValueError:
            rejected += 1
            log.write(str(line_number) + "\n")

print("Total:", total)
print("Rejected:", rejected)