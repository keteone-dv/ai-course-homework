is_vip = False
is_guest = False

cart_total = float(input("Enter total price of your cart: "))

vip_answer = input("Are you a VIP member? y/n: ").lower().strip()
if vip_answer == "y":
    is_vip = True
elif vip_answer != "n":
    print("Invalid input")

promo_code = input("Enter promo code (or press Enter to skip): ").strip()

guest_answer = input("Are you a guest user? y/n: ").lower().strip()
if guest_answer == "y":
    is_guest = True
elif guest_answer != "n":
    print("Invalid input")

print("==================")

# Free shipping: cart total is $50 or more OR the customer is a VIP member
if cart_total >= 50 or is_vip:
    print("You get free shipping")
else:
    print("You need to pay for shipping")

# Discount: promo code entered AND the customer is NOT a guest
if promo_code and not is_guest:
    if promo_code == "SAVE10":
        cart_total -= cart_total * 10 / 100
        print(f"10% discount applied. Final price: {cart_total:.2f}")
    else:
        print(f"Invalid promo code. Final price: {cart_total:.2f}")
else:
    print(f"No discount. Final price: {cart_total:.2f}")


    