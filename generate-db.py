import csv
import os
import locale

products = []

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')

def format_currency(value):
    return locale.currency(value, grouping=True)

def load_data(filename):
    products.clear()
    with open(filename, 'r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            products.append({
                "id": int(row['id']),
                "name": row['name'],
                "desc": row['desc'],
                "price": float(row['price']),
                "quantity": int(row['quantity'])
            })
    return products

def save_data(filename):
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        fieldnames = ['id', 'name', 'desc', 'price', 'quantity']
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        for p in products:
            writer.writerow(p)

def show_products():
    print("\n--- PRODUKTER ---")
    i = 1
    for product in products:
        print(f"{i} - {product['id']} - {product['name']} - {product['desc']} - "
              f"{format_currency(product['price'])} - {product['quantity']}")
        i += 1
    print("-----------------\n")

def get_product_by_id(pid):
    for p in products:
        if p["id"] == pid:
            return p
    return None

def remove_product_by_id(pid):
    for i, p in enumerate(products):
        if p["id"] == pid:
            borttagen = products.pop(i)
            return borttagen
    return None

def next_id():
    if not products:
        return 1
    return max(p['id'] for p in products) + 1

def add_product():
    
    found_max = max(products, key=lambda id: ['id'] )
    print(found_max)
    max_id = found_max['id']
    
    name = input("Produktnamn: ")
    desc = input("Beskrivning: ")
    price = float(input("Pris: "))
    quantity = int(input("Antal: "))
    new_prod = {
        "id": next_id(),
        "name": name,
        "desc": desc,
        "price": price,
        "quantity": quantity
    }
    products.append(new_prod)
    print(f"Produkten {name} tillagd med id {new_prod['id']}")

filename = 'db_products.csv'
products = load_data(filename)

while True:
    print("1. Lista produkter")
    print("2. Visa en produkt via id")
    print("3. Ta bort produkt via id")
    print("4. Lägg till produkt")
    print("0. Avsluta")
    choice = input("Välj: ")

    if choice == "1":
        show_products()
    elif choice == "2":
        pid = int(input("Vilket id vill du se: "))
        product = get_product_by_id(pid)
        if product:
            print(f"Produkt: {product['id']} - {product['name']} - {product['desc']} "
                  f"- {format_currency(product['price'])} - {product['quantity']}")
        else:
            print("Ingen produkt med det id")
    elif choice == "3":
        pid = int(input("Vilket id vill du ta bort: "))
        borttagen = remove_product_by_id(pid)
        if borttagen:
            print(f"Produkten {borttagen['name']} är borttagen")
            save_data(filename)
        else:
            print("Ingen produkt med det id")
    elif choice == "4":
        add_product()
        save_data(filename)
    elif choice == "0":
        save_data(filename)
        break
    else:
        print("Fel val")