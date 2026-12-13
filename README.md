# Shop Sales Analyzer

A Python tool that helps small shop owners understand their sales
from a simple CSV file.

## The problem
Many small shops record sales in a notebook and can't easily see
which products earn the most profit or which have a very low margin.

## What it does
- Calculates the profit for each product
- Shows total sales and total profit
- Finds the most profitable product
- Lists low-margin products (margin of 10% or less)
- Saves a report to shop_report.txt
- Calculates return on cost and finds the best-return product

## Input format
```
product,unit,quantity_sold,cost_price,selling_price
rice,1kg,20,75,85
dal,1kg,15,120,140
```

## How to run
1. Keep shop.csv and shop_analyzer.py in the same folder.
2. Run: python shop_analyzer.py

## Example output
```
Total sales: 22740
Total profit: 3210
Best product: sugar (500)
Low margin products: ['oil', 'chocolates', 'munch']
```

## Note
The sample data is for testing. Replace it with a shop's real sales.

## What I learned

- I learned to read a CSV file and calculate profit, totals and margins.
- I learned that `<` and `<=` give different results at exactly 10.
- I learned that messy data, like `12 box` in a number column, has to be cleaned first.
- I learned that different measures answer different questions: sugar earns the most profit, but ata gives the best return on money spent.
- A mistake I made was putting lines outside the loop.
- Next I want to add error handling, sorting by profit, and an Excel dashboard.
