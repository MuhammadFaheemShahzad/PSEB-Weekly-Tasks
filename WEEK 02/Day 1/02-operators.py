
notebook_price = 250
notebooks = 4
pen_price = 60
pens = 3
payment_done = True

notebooks_total = notebook_price * notebooks
pens_total = pen_price * pens
total_bill = notebooks_total + pens_total

print(f"Notebooks total = Rs {notebooks_total}")
print(f"Pens total = Rs {pens_total}")
print(f"Total bill = Rs {total_bill}")
print(f"Payment done: {payment_done}")

print(f"Type of notebook_price: {type(notebook_price)}")
print(f"Type of total_bill: {type(total_bill)}")
print(f"Type of payment_done: {type(payment_done)}")
print(f"{'*' * 20}")