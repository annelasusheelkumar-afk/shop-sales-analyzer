def analyze_shop(filename):
  import csv
  file = open(filename, "r")
  reader = csv.reader(file)
  next(reader)
  total_sales = 0
  total_profit = 0

  best_profit = 0
  best_product = ""

  best_return = 0
  best_return_product = ""

  low_margin = []

  for row in reader:
    name = row[0]
    quantity = int(row[2])
    cost = int(row[3])
    selling = int(row[4])
    profit = (selling - cost) * quantity
    total_sales = total_sales + (selling * quantity)
    total_profit = total_profit + profit
    print(name, "Profit:", profit)

    if profit > best_profit:
      best_profit = profit
      best_product = name

    return_on_cost = (selling - cost) * 100 / cost
    if return_on_cost > best_return:
      best_return = return_on_cost
      best_return_product = name

    margin = (selling - cost) * 100 / selling
    if margin <= 10:
      low_margin.append(name)
    print(name, "Return on Cost:", round(return_on_cost, 1))

  print("Best return product:", best_return_product, "with", round(best_return, 1), "%")
  print("Low margin products:", low_margin)
  print("Best product:", best_product)
  print("Total sales:", total_sales)
  print("Total profit:", total_profit)
  file.close()
  
    with open("shop_report.txt", "w") as out:
    out.write("Total sales: " + str(total_sales) + "\n")
    out.write("Total profit: " + str(total_profit) + "\n")
    out.write("Best product: " + best_product + " (" + str(best_profit) + ")\n")
    out.write("Low margin products: " + str(low_margin) + "\n")
    out.write("Best return on cost: " + best_return_product + " (" + str(round(best_return, 1)) + "%)\n")
  
  return total_sales, total_profit, best_product, low_margin, best_profit, best_return, best_return_product

total_sales, total_profit, best_product, low_margin, best_profit, best_return, best_return_product = analyze_shop("shop.csv")
