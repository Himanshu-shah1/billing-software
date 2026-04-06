import streamlit as st
import random

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Billing Software", layout="wide")

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
/* Background */
body {
    background: linear-gradient(135deg, #1e3c72, #2a5298);
}

/* Title Animation */
.title {
    font-size: 50px;
    font-weight: bold;
    text-align: center;
    color: white;
    animation: pop 1.2s ease-out;
}

@keyframes pop {
    0% {transform: scale(0.5); opacity: 0;}
    100% {transform: scale(1); opacity: 1;}
}

/* Card Style */
.card {
    background: white;
    padding: 15px;
    border-radius: 15px;
    box-shadow: 0px 4px 15px rgba(0,0,0,0.2);
}

/* Footer Animation */
.footer {
    position: fixed;
    bottom: 0;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 18px;
    animation: slide 10s linear infinite;
}

@keyframes slide {
    0% {transform: translateX(-100%);}
    100% {transform: translateX(100%);}
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.markdown('<div class="title">🧾 Billing Software</div>', unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "products" not in st.session_state:
    st.session_state.products = {
        "Medical": {"Sanitizer": 2, "Mask": 5},
        "Grocery": {"Rice": 10, "Oil": 12},
        "Cold Drinks": {"Coke": 20, "Sprite": 18}
    }

# ---------------- CUSTOMER DETAILS ----------------
st.markdown("### 👤 Customer Details")

col1, col2, col3 = st.columns(3)
with col1:
    name = st.text_input("Customer Name")
with col2:
    phone = st.text_input("Phone Number")
with col3:
    bill_no = random.randint(1000, 9999)
    st.text_input("Bill No", value=bill_no, disabled=True)

# ---------------- PRODUCT MANAGEMENT ----------------
st.sidebar.title("⚙️ Manage Products")

category = st.sidebar.selectbox("Select Category", list(st.session_state.products.keys()))

# Add Product
st.sidebar.subheader("➕ Add Product")
new_name = st.sidebar.text_input("Product Name")
new_price = st.sidebar.number_input("Price", min_value=0)

if st.sidebar.button("Add Product"):
    if new_name:
        st.session_state.products[category][new_name] = new_price
        st.sidebar.success("Added!")

# Delete Product
st.sidebar.subheader("❌ Delete Product")
del_item = st.sidebar.selectbox("Select Product", list(st.session_state.products[category].keys()))

if st.sidebar.button("Delete"):
    del st.session_state.products[category][del_item]
    st.sidebar.warning("Deleted!")

# ---------------- BILLING UI ----------------
st.markdown("### 🛒 Products")

cart = {}

for cat, items in st.session_state.products.items():
    st.markdown(f"#### {cat}")
    cols = st.columns(len(items))

    for i, (item, price) in enumerate(items.items()):
        qty = cols[i].number_input(f"{item} (₹{price})", 0, 10, 0)
        if qty > 0:
            cart[item] = (qty, price)

# ---------------- TOTAL CALCULATION ----------------
if st.button("💰 Generate Bill"):

    if name == "" or phone == "":
        st.error("Enter customer details")
    elif not cart:
        st.warning("No products selected")
    else:
        total = 0
        st.markdown("### 🧾 Bill Summary")

        for item, (qty, price) in cart.items():
            cost = qty * price
            total += cost
            st.write(f"{item} - {qty} x {price} = ₹{cost}")

        tax = round(total * 0.05, 2)
        grand_total = total + tax

        st.markdown("---")
        st.write(f"**Subtotal:** ₹{total}")
        st.write(f"**Tax (5%):** ₹{tax}")
        st.write(f"### ✅ Total: ₹{grand_total}")

# ---------------- FOOTER ----------------
st.markdown('<div class="footer">Made by Himanshu Shah 🚀</div>', unsafe_allow_html=True)
