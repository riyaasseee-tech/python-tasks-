for attempt in range(3):
  filename = input().strip()
  try:
    with open(filename, "r") as f:
      count = sum(1 for line in f if line.strip())
    print(f"Rows: {count}")
    break
  except FileNotFoundError:
    print("File not found")
else:
  print("Limit reached")



  import csv

try:
  with open("sales.csv", "r", newline="") as f:
    row = next(csv.reader(f))
    amount = float(row[0])
    items = int(row[1])
    price = amount / items
except FileNotFoundError:
  print("File not found")
except (ValueError, IndexError):
  print("Invalid numbers")
except ZeroDivisionError:
  print("Cannot divide by zero")
else:
  print(f"Price: {price:.2f}")




  import csv

with open("marks.csv", "r", newline="") as f:
  for row in csv.reader(f):
    if not row:
      continue
    name = row[0].strip()
    try:
      if len(row) != 6:
        raise ValueError("Missing or extra marks")
      marks = [int(m) for m in row[1:]]
      if any(m < 0 or m > 100 for m in marks):
        raise ValueError("Mark out of range")
      avg = sum(marks) / 5
      print(f"{name}: {avg:.1f}")
    except ValueError:
      print(f"{name}: Invalid marks")




      class RangeError(Exception):
  pass


text_count = 0
range_count = 0
valid_readings = []

with open("sensor.txt", "r") as f:
  for line in f:
    raw = line.strip()
    if not raw:
      continue
    try:
      temp = float(raw)
      if temp < -40 or temp > 125:
        raise RangeError("Temperature out of range")
      valid_readings.append(raw)
    except ValueError:
      text_count += 1
    except RangeError:
      range_count += 1

with open("clean.txt", "w") as out:
  for val in valid_readings:
    out.write(val + "\n")

print(f"Text={text_count}, Range={range_count}")



import json


def read_sales(filename="sales.json"):
  with open(filename, "r") as f:
    return json.load(f)


def main():
  try:
    data = read_sales()
    print(f"Total: {sum(data)}")
  except FileNotFoundError:
    print("File not found")
  except json.JSONDecodeError:
    print("Invalid JSON")
  finally:
    print("Done")


if __name__ == "__main__":
  main()





  total = 0
rejected = 0

with open("values.txt", "r") as infile, open("errors.log", "a") as logfile:
  for line_no, line in enumerate(infile, start=1):
    try:
      total += int(line.strip())
    except ValueError:
      logfile.write(f"{line_no}\n")
      rejected += 1

print(f"Total: {total}, Rejected: {rejected}")