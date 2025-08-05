# ecommerce_app.py
import streamlit as st

# ------------------ OOP CLASSES ------------------

class Product:
    def __init__(self, pid, name, price):
        self.pid = pid
        self.name = name
        self.price = price

class Cart:
    def __init__(self):
        self.items = []

    def add_item(self, product, quantity):
        self.items.append({"product": product, "quantity": quantity})

    def remove_item(self, pid):
        self.items = [item for item in self.items if item["product"].pid != pid]

    def total_price(self):
        return sum(item["product"].price * item["quantity"] for item in self.items)

    def clear_cart(self):
        self.items = []

# ------------------ INITIAL DATA ------------------

products = [
    Product(1, "Laptop", 55000),
    Product(2, "Smartphone", 25000),
    Product(3, "Headphones", 2000),
    Product(4, "Keyboard", 1500),
]

# ------------------ STREAMLIT APP ------------------

st.set_page_config(page_title="Simple E-Commerce", page_icon="🛒")

# Session state for cart
if "cart" not in st.session_state:
    st.session_state.cart = Cart()

st.title("🛒 Simple E-Commerce Store")

# Product listing
st.header("Available Products")
for product in products:
    st.write(f"**{product.name}** - ₹{product.price}")
    qty = st.number_input(f"Quantity for {product.name}", min_value=1, max_value=10, key=f"qty_{product.pid}")
    if st.button(f"Add to Cart - {product.name}", key=f"btn_{product.pid}"):
        st.session_state.cart.add_item(product, qty)
        st.success(f"{qty} × {product.name} added to cart!")

# Cart section
st.header("🛍 Your Cart")
if st.session_state.cart.items:
    for item in st.session_state.cart.items:
        st.write(f"{item['quantity']} × {item['product'].name} = ₹{item['product'].price * item['quantity']}")
        if st.button(f"Remove {item['product'].name}", key=f"rm_{item['product'].pid}"):
            st.session_state.cart.remove_item(item["product"].pid)
            st.warning(f"{item['product'].name} removed from cart.")

    st.write(f"**Total: ₹{st.session_state.cart.total_price()}**")
    if st.button("Checkout"):
        st.success("✅ Purchase Successful!")
        st.session_state.cart.clear_cart()
else:
    st.info("Your cart is empty.")

