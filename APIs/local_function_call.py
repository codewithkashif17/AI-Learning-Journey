def get_product_price(product_id):
    products = {
        1 : {"name" : "keyboard", "price" : 50},
        2 : {"name" : "keyboard", "price" : 50},
        3 : {"name" : "keyboard", "price" : 50},
        4 : {"name" : "keyboard", "price" : 50},
    }

    return products.get(product_id)


product = get_product_price(2)

print(product)