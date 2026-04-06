import streamlit as st
import random
import os

st.set_page_config(page_title="Billing Software", layout="wide")

# ------------------ CSS (ADVANCED UI + ANIMATIONS) ------------------
st.markdown("""
<style>

/* Background */
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Glass Card */
.main {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 20px;
    backdrop-filter: blur(15px);
    animation: fadeIn 1s ease-in-out;
}

/* Title Animation */
.title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: white;
    animation: pop 1.2s ease;
}

/* Buttons */
.stButton>button {
    background: linear-gradient(45deg, #ff416c, #ff4b2b);
    color: white;
    border-radius: 10px;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.1);
}

/* Footer */
.footer {
    position: fixed;
    bottom: 0;
    width: 100%;
    text-align: center;
    color: white;
    animation: slideUp 2s ease;
}

/* Animations */
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

@keyframes pop {
    0% {transform: scale(0.5);}
    100% {transform: scale(1);}
}

@keyframes slideUp {
    from {transform: translateY(100px);}
    to {transform: translateY(0);}
}

</style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------
st.markdown('<div class="title">🧾 Smart Billing Software</div>', unsafe_allow_html=True)

# ------------------ SESSION STATE ------------------
if "products" not in st.session_state:
    st.session_state.products = {
        "Medical": {"Sanitizer": 2, "Mask": 5},
        "Grocery": {"Rice": 10, "Oil": 10},
        "Cold Drinks": {"Coke": 10, "Sprite": 10}
    }

# ------------------ CUSTOMER ------------------
st.subheader("Customer Details")
col1, col2, col3 = st.columns(3)

with col1:
    name = st.text_input("Name")

with col2:
    phone = st.text_input("Phone")

with col3:
    bill_no = st.text_input("Bill No", value=str(random.randint(1000, 9999)))

# ------------------ PRODUCT MANAGEMENT ------------------
st.subheader("⚙️ Manage Products")

category = st.selectbox("Select Category", list(st.session_state.products.keys()))

col1, col2, col3 = st.columns(3)

with col1:
    new_item = st.text_input("New Item Name")

with col2:
    price = st.number_input("Price", min_value=1)

with col3:
    if st.button("➕ Add Item"):
        if new_item:
            st.session_state.products[category][new_item] = price
            st.success("Item Added!")

# Delete
item_to_delete = st.selectbox("Delete Item", list(st.session_state.products[category].keys()))
if st.button("❌ Delete Item"):
    del st.session_state.products[category][item_to_delete]
    st.warning("Item Deleted")

# ------------------ BILLING ------------------
st.subheader("🛒 Billing Section")

quantities = {}
total = 0

for cat, items in st.session_state.products.items():
    st.markdown(f"### {cat}")
    cols = st.columns(3)

    i = 0
    for item, price in items.items():
        with cols[i % 3]:
            qty = st.number_input(f"{item} (₹{price})", min_value=0, key=item)
            quantities[item] = (qty, price)
        i += 1

# ------------------ CALCULATE ------------------
if st.button("💰 Generate Bill"):
    bill_text = f"Bill No: {bill_no}\nCustomer: {name}\nPhone: {phone}\n\n"

    for item, (qty, price) in quantities.items():
        if qty > 0:
            subtotal = qty * price
            total += subtotal
            bill_text += f"{item} x{qty} = ₹{subtotal}\n"

    tax = total * 0.05
    final = total + tax

    bill_text += f"\nTax: ₹{tax}"
    bill_text += f"\nTotal: ₹{final}"

    st.text_area("🧾 Bill", bill_text, height=300)

    # Save
    if st.button("💾 Save Bill"):
        if not os.path.exists("bills"):
            os.makedirs("bills")

        with open(f"bills/{bill_no}.txt", "w") as f:
            f.write(bill_text)

        st.success("Bill Saved!")

# ------------------ SEARCH ------------------
st.subheader("🔍 Search Bill")
search = st.text_input("Enter Bill No")

if st.button("Search"):
    try:
        with open(f"bills/{search}.txt") as f:
            st.text(f.read())
    except:
        st.error("Not Found")

# ------------------ FOOTER ------------------
st.markdown("""
<div class="footer">
    Made by Himanshu Shah 🚀
</div>
""", unsafe_allow_html=True)
