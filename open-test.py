import csv
import os
import locale

products = []           #lista

def format_currency(value):
    return locale.currency(value,grouping=True)


def load_data(filename): 
    with open(filename, 'r') as file:       #öppnar en fil med read rättighet
        reader = csv.DictReader(file)
        for row in reader:
            id = int(row['id'])
            name = row['name']
            desc = row['desc']
            price = float(row['price'])
            quantity = int(row['quantity'])
            
            products.append(
                {                   
                    "id": id,       
                    "name": name,
                    "desc": desc,
                    "price": price,
                    "quantity": quantity
                }
            )
   
    return products
#TODO: hur gör man så funktionen load_data returnerar products istället?      
#TODO: gör så man kan se en numrerad lista som börjar på 1.
#TODO: skriv en funktion som returnerar en specifik produkt med hjälp av id
#TODO: skriv en funktion som tar bort en specifik produkt med hjälp av id

locale.setlocale(locale.LC_ALL, 'sv_SE.UTF-8')  

products = load_data('db_products.csv')

i = 1
for product in products:
    print(f"{i} ::: {product['name']} ::: {product['desc']} ::: {product['price']} ::: {product['quantity']}")
    i +=1

while True:
    id = int(input("Vilken produkt ska du ha: "))
    product = products[id-1]
    if id == 0:
        break
        
    print(f"{id} ::: {product['id']} ::: {product['name']} ::: {product['desc']} ::: {product['price']} ::: {product['quantity']}")
    
while True:
    id_remove = int(input("Vilken produkt vill du ta bort"))
    borttagen_product = products.pop(id_remove - 1)
    print(f"Produkten {borttagen_product ['name']} har blivit borttagen")
    if id_remove == 0:
        break
    
Plats = 1
for product in products:
    print(f"Nya produkter\n{Plats} - {product['name']} - {product['desc']} - {product['price']} - {product['quantity']}")
    Plats += 1