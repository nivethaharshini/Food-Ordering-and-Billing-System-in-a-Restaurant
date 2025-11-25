from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from urllib.parse import quote
from datetime import datetime
from .models import Order

def home(request):
    return render(request, 'foodapp/home.html')

def menu(request):
    return render(request, 'foodapp/menu.html')

def order(request):
    if request.method == "POST":
        name = request.POST.get("name")
        mobile = request.POST.get("phone")

        prices = {
            "Chicken Soup": 200,
            "Chicken Tandoori": 300,
            "Chicken Briyani": 300,
            "Chicken Tikka": 220,
            "Chicken Lollipop": 200,
        }

        total_amount = 0
        order_details = {}

        for dish, price_per_item in prices.items():
            qty = int(request.POST.get(dish, 0))
            if qty > 0:
                line_total = qty * price_per_item
                order_details[dish] = line_total
                total_amount += line_total

                order_obj = Order(
                    dish_name=dish,
                    customer_name=name,
                    phone=mobile,
                    quantity=qty,
                    price=price_per_item,
                    total=line_total,
                )
                order_obj.save()

        
        if not order_details:
            return render(request, "foodapp/order.html", {"error": "Please order at least one dish."})


        today = datetime.today().strftime("%A")
        offer_applied = None
        offer_price = 0

        if today == "Wednesday":
            offer_applied = "Wednesday Special: 2 Biryani + Soup + Coke"
            offer_price = 700
            total_amount += offer_price

        elif today == "Sunday":
            offer_applied = "Sunday Special: 4 Biryani + Tikka + Coke"
            offer_price = 1200
            total_amount += offer_price

        message = f"Bill for {name}\n"
        message += "--------------------\n"

        for item, amount in order_details.items():
            message += f"{item}: ₹{amount}\n"

        if offer_applied:
            message += f"\nOffer Applied: {offer_applied} - ₹{offer_price}\n"

        message += f"\nTotal Amount: ₹{total_amount}\n"
        message += "Thanks for ordering!"

        encoded_msg = quote(message)
        whatsapp_link = f"https://wa.me/91{mobile}?text={encoded_msg}"

        return render(request, "foodapp/bill.html", {
            "customer_name": name,
            "mobile": mobile,
            "order_details": order_details,
            "offer_applied": offer_applied,
            "offer_price": offer_price,
            "total": total_amount,
            "whatsapp_link": whatsapp_link,
        })

    return render(request, "foodapp/order.html")

def bill_view(request):
    customer = " "
    total = 0
    items = []


    message = f"Bill for {customer}%0A"
    message += "-----------------------%0A"

    for item in items:
        message += f"{item['name']} - {item['qty']} x {item['price']}%0A"

    message += "-----------------------%0A"
    message += f"Total: ₹{total}%0A"
    message += "Thanks for ordering!"

    return render(request, "foodapp/bill.html", {"customer_name": customer ,"message": message})



def cancel_order_view(request,customer_name):
    orders = Order.objects.filter(customer_name=customer_name, status='pending')
    if orders.exists():
        orders.update(status='cancelled')
    return redirect('order')

@login_required(login_url='login')
def kitchen_view(request):
    orders = Order.objects.filter(status='pending').order_by('-id')  
    return render(request, 'foodapp/kitchen.html', {'orders': orders})

@login_required(login_url='login')
def complete_order(request, order_id):
    order = Order.objects.get(id=order_id)
    order.status = 'completed'
    order.save()
    return redirect('kitchen')

@login_required(login_url='login')
def completed_orders_view(request):
    orders = Order.objects.filter(status='completed').order_by('-id')
    return render(request, 'foodapp/completed_orders.html', {'orders': orders})
