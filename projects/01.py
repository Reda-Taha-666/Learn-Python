order1 = 'pizzze'
order1Qut = 1
order1Price = 20

order2 = 'Cola'
order2Qut = 2
order2Price = 5

order3 = 'Water'
order3Qut = 2
order3Price = 1.5

order1Cost = order1Qut * order1Price
order2Cost = order2Qut * order2Price
order3Cost = order3Qut * order3Price

total = order1Cost +order2Cost + order3Cost
tax = total * 0.15
total_cost = total + tax

# final bill

print('    SEHHA & HANA \n      RESTAURANT   ')
print(f"1 : {order1} = {order1Qut} x {order1Price} = {order1Cost} $")
print(f"1 : {order2} = {order2Qut} x {order2Price} = {order2Cost} $")
print(f"1 : {order3} = {order3Qut} x {order3Price} = {order3Cost} $")

print("--------------------------------")
print(f"Total = {total} $")
print(f"Tax = {tax}")
print("--------------------------------")
print(f"Total Cost = {total_cost}")
print("Thank You")