def calculate_discount(price, user_type):
    discount=0.1 if user_type == 'vip' else 0.0
    breakpoint()
    final_price=price*(1-discount)
    return final_price
calculate_discount(100, 'regular')
calculate_discount(100, 'vip')
