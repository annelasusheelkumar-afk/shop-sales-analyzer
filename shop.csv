def analyze_shop(filename):
  import csv
  file = open(filename, "r")
  reader = csv.reader(file)
  next(reader)
  total_sales = 0
  total_profit = 0 

  best_profit = 0
  best_product = ""

  low_margin = []


  for row in reader:
    name = row[0]
    quantity = int(row[2])
    cost = int(row[3])
    selling = int(row[4])
    profit = (selling - cost) * quantity
    total_sales = total_sales + (selling * quantity)
    total_profit = total_profit + profit
    print(name, profit)

    if profit > best_profit:

      best_profit = profit
      best_product = name

    margin = (selling - cost) * 100 / selling
    if margin <= 10:
      low_margin.append(name)

  print("Low margin products:", low_margin)


  print("Best product:", best_product)

  print("Total sales:", total_sales)
  print("Total profit:", total_profit)
  file.close()
  return total_sales, total_profit, best_product, low_margin

  analyze_shop("shop.csv")
