inventory = {
    "rice": {
        "quantity": 25,
        "cost_price": 3500,
        "selling_price": 4500
    },
    "beans": {
        "quantity": 18,
        "cost_price": 2800,
        "selling_price": 3500
    },
    "vegetable_oil": {
        "quantity": 12,
        "cost_price": 4500,
        "selling_price": 5500
    },
    "bread": {
        "quantity": 30,
        "cost_price": 900,
        "selling_price": 1200
    },
    "milk": {
        "quantity": 20,
        "cost_price": 1800,
        "selling_price": 2300
    },
    "sugar": {
        "quantity": 15,
        "cost_price": 1500,
        "selling_price": 2000
    },
    "noodles": {
        "quantity": 40,
        "cost_price": 400,
        "selling_price": 550
    },
    "eggs": {
        "quantity": 10,
        "cost_price": 4200,
        "selling_price": 5000
    },
    "tomato_paste": {
        "quantity": 25,
        "cost_price": 700,
        "selling_price": 950
    },
    "spaghetti": {
        "quantity": 22,
        "cost_price": 1100,
        "selling_price": 1500
    }
}


orders = [
    {
        "order_id": "ORD001",
        "customer": "James",
        "payment_status": "Paid",
        "items": {"rice": 5, "beans": 3, "milk": 2}
    },
    {
        "order_id": "ORD002",
        "customer": "Kemi",
        "payment_status": "Pending",
        "items": {"bread": 4, "eggs": 2}
    },
    {
        "order_id": "ORD003",
        "customer": "David",
        "payment_status": "Paid",
        "items": {"vegetable_oil": 4, "rice": 6}
    },
    {
        "order_id": "ORD004",
        "customer": "Sarah",
        "payment_status": "Paid",
        "items": {"milk": 5, "sugar": 4, "bread": 6}
    },
    {
        "order_id": "ORD005",
        "customer": "Emmanuel",
        "payment_status": "Cancelled",
        "items": {"rice": 12, "beans": 5}
    },
    {
        "order_id": "ORD006",
        "customer": "Amaka",
        "payment_status": "Paid",
        "items": {"noodles": 15, "eggs": 3}
    },
    {
        "order_id": "ORD007",
        "customer": "Daniel",
        "payment_status": "Paid",
        "items": {"rice": 10, "beans": 8, "vegetable_oil": 3}
    },
    {
        "order_id": "ORD008",
        "customer": "Grace",
        "payment_status": "Paid",
        "items": {"rice": 8, "milk": 4}
    },
    {
        "order_id": "ORD009",
        "customer": "Samuel",
        "payment_status": "Paid",
        "items": {"bread": 10, "sugar": 5}
    },
    {
        "order_id": "ORD010",
        "customer": "Esther",
        "payment_status": "Paid",
        "items": {"spaghetti": 12, "tomato_paste": 8}
    },
    {
        "order_id": "ORD011",
        "customer": "John",
        "payment_status": "Pending",
        "items": {"milk": 8, "noodles": 10}
    },
    {
        "order_id": "ORD012",
        "customer": "Blessing",
        "payment_status": "Paid",
        "items": {"beans": 9, "eggs": 4}
    },
    {
        "order_id": "ORD013",
        "customer": "Michael",
        "payment_status": "Paid",
        "items": {"rice": 3, "beans": 5}
    },
    {
        "order_id": "ORD014",
        "customer": "Ada",
        "payment_status": "Paid",
        "items": {"vegetable_oil": 6, "bread": 2}
    },
    {
        "order_id": "ORD015",
        "customer": "Joshua",
        "payment_status": "Paid",
        "items": {"noodles": 20, "milk": 8, "eggs": 5}
    },
    {
        "order_id": "ORD016",
        "customer": "Faith",
        "payment_status": "Cancelled",
        "items": {"sugar": 10, "bread": 12}
    },
    {
        "order_id": "ORD017",
        "customer": "Victor",
        "payment_status": "Paid",
        "items": {"rice": 7, "beans": 4, "milk": 3}
    },
    {
        "order_id": "ORD018",
        "customer": "Precious",
        "payment_status": "Paid",
        "items": {"tomato_paste": 12, "spaghetti": 8}
    },
    {
        "order_id": "ORD019",
        "customer": "Peter",
        "payment_status": "Paid",
        "items": {"eggs": 4, "bread": 5}
    },
    {
        "order_id": "ORD020",
        "customer": "Ruth",
        "payment_status": "Paid",
        "items": {"rice": 1, "sugar": 3}
    },
    {
        "order_id": "ORD021",
        "customer": "Joseph",
        "payment_status": "Paid",
        "items": {"vegetable_oil": 4, "milk": 3}
    },
    {
        "order_id": "ORD022",
        "customer": "Mary",
        "payment_status": "Paid",
        "items": {"beans": 6, "spaghetti": 5}
    },
    {
        "order_id": "ORD023",
        "customer": "Paul",
        "payment_status": "Pending",
        "items": {"rice": 20, "eggs": 5}
    },
    {
        "order_id": "ORD024",
        "customer": "Deborah",
        "payment_status": "Paid",
        "items": {"noodles": 8, "tomato_paste": 6}
    },
    {
        "order_id": "ORD025",
        "customer": "Olamide",
        "payment_status": "Paid",
        "items": {"rice": 10, "vegetable_oil": 5, "beans": 8}
    }
]
restocking_budget = 150_000


organised_data = {}
paid_payment = 0
pending_payment = 0
cancelled_payment = 0
paid_orders = {}
for transactions in orders:
    items = transactions['items']
    payment_status = transactions['payment_status']
    customer = transactions['customer']
    order_id = transactions['order_id']

    organised_data[order_id] = {payment_status: {customer: items}}
# print(organised_data) 

#no need to restructue the data strucuture of out invesntory we can acess it easily

total_orders_count = len(organised_data)

for order_id, order_details in organised_data.items():
    for payment_status, customer_details in order_details.items():
        payment_status = payment_status.lower().strip()
        for customer, items_bought in customer_details.items():
            for product, product_qty in items_bought.items():
                if payment_status == 'paid':
                    paid_payment += 1
                    if product not in paid_orders.keys():
                            paid_orders[product] = product_qty
                    elif product in paid_orders.keys():
                        paid_orders[product] += product_qty
                    
                    
                elif payment_status == 'pending':
                    pending_payment += 1
                elif payment_status == 'cancelled':
                    cancelled_payment += 1
                
print(paid_orders)      


for product in inventory.keys() and paid_orders.keys():
    total = inventory[product]['quantity'] - paid_orders[product]
    print(total)