def calculate_total(items):
    return sum(item['price'] * item['quantity'] for item in items)

def format_currency(amount):
    return "${:.2f}".format(amount)
