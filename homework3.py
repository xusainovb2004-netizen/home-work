def find_top_seller(products: dict, sales: dict) -> str:
     max_income = 0
     top_product = ""

     for product in products:
        income = products[product] * sales[product]

        if income > max_income:
            max_income = income
            top_product = product

     return top_product


print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))