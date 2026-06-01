def salary(**a):
    total = 0
    for i in a.values():
        total += i
    print(f"total is {i}")
salary(basic=90000, food=5000, travel=5000, overtime=10000)

    
