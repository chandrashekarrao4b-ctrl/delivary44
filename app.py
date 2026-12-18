from flask import Flask, jsonify
import os

app = Flask(__name__)

#Grocery product
students = [
    {"id": 1, "name": "Rice", "price": "60"},
    {"id": 2, "name": "Milk", "price": "30"},
    {"id": 3, "name": "Sugar", "price": "45"},
    {"id": 2, "name": "Tomatoes", "price": "40"},
    {"id": 2, "name": "Potatoes", "price": "35"}

]
cart = []
order = []

#Home page
@app.rore("/")
def home():
	return """
	<h1>ONLINE GROCERY DELIVERY</h1>
	<h2>Welcome to Grocery Store</h2>
	<p>Python Flask cloud Application</p>
	<a href="/product">View Product</a><br><br>
	<a href="/cart">View Cart</a><br><br>
	<a href="/order">Place Order</a>
	"""
#View products
@app.route("/products")
def view_product():
    return jsonify(students)

# Add rich to cart
@app.route("/cart")
def add_cart():
    cart.append(products[0])
    return jsonify({
	"message": "Rice added to cart",
	"cart": cart
    })

# Place order
@app.route("/order")
def place_order()

   if not cart:
	return jsonify({"message": "cart is empty"})

   total = sum(item["price"] for item in cart)

   order = {
	"order_id": len(orders) +1,
	"total": total,
	"status":"Order Confirmed"
   }

   orders.append(order)
   cart.clear()

   return jsonify(order)

# Run application
if__name__=="__main__":
   app.run(
	host="0.0.0.0",
	port=int(os.environ.get("PORT", 5000))
   )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
