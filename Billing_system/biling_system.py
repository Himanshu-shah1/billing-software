import streamlit as st
import random
import os

st.set_page_config(page_title="Billing Software", layout="wide")

# -------------------- CSS (ADVANCED UI + ANIMATION) --------------------
st.markdown("""
<style>

body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Title Animation */
.title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: white;
    animation: pop 1s ease;
}
@keyframes pop {
    0% {transform: scale(0.5); opacity: 0;}
    100% {transform: scale(1); opacity: 1;}
}

/* Card UI */
.card {
    background: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    backdrop-filter: blur(10px);
    color: white;
    animation: fadeIn 1s ease-in-out;
}

/* Fade animation */
@keyframes fadeIn {
    from {opacity: 0;}
    to {opacity: 1;}
}

/* Buttons */
.stButton>button {
    background: linear-gradient(45deg, #ff416c, #ff4b2b);
    color: white;
    border-radius: 10px;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.05);
}

/* Footer animation */
.footer {
    position: fixed;
    bottom: 0;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 18px;
    animation: slide 8s linear infinite;
}
@keyframes slide {
    from {transform: translateX(-100%);}
    to {transform: translateX(100%);}
}

</style>
""", unsafe_allow_html=True)

# -------------------- TITLE --------------------
st.markdown('<div class="title">🧾 Billing Software</div>', unsafe_allow_html=True)

# -------------------- SESSION STATE --------------------
if "products" not in st.session_state:
    st.session_state.products = {
        "Medical": {"Sanitizer": 2, "Mask": 5},
        "Grocery": {"Rice": 10, "Oil": 10},
        "Cold Drinks": {"Coke": 10, "Sprite": 10}
    }

# -------------------- CUSTOMER --------------------
st.markdown("## 👤 Customer Details")

col1, col2, col3 = st.columns(3)
with col1:
    name = st.text_input("Name")
with col2:
    phone = st.text_input("Phone")
with col3:
    bill_no = st.text_input("Bill No", value=str(random.randint(1000,9999)))

# -------------------- PRODUCT MANAGEMENT --------------------
st.markdown("## ⚙️ Manage Products")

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

# Edit/Delete
item_list = list(st.session_state.products[category].keys())
selected_item = st.selectbox("Select Item", item_list)

col1, col2 = st.columns(2)

with col1:
    new_price = st.number_input("Edit Price", min_value=1)
    if st.button("✏️ Update"):
        st.session_state.products[category][selected_item] = new_price
        st.success("Updated!")

with col2:
    if st.button("❌ Delete"):
        del st.session_state.products[category][selected_item]
        st.success("Deleted!")

# -------------------- BILLING --------------------
st.markdown("## 🛒 Create Bill")

quantities = {}

for cat, items in st.session_state.products.items():
    st.markdown(f"### {cat}")
    cols = st.columns(3)
    i = 0
    for item, price in items.items():
        with cols[i % 3]:
            quantities[item] = st.number_input(f"{item} (₹{price})", min_value=0)
        i += 1

# -------------------- CALCULATE --------------------
if st.button("💰 Generate Bill"):
    total = 0
    bill_text = f"Bill No: {bill_no}\nCustomer: {name}\nPhone: {phone}\n\n"

    for cat, items in st.session_state.products.items():
        for item, price in items.items():
            qty = quantities[item]
            if qty > 0:
                cost = qty * price
                total += cost
                bill_text += f"{item} x{qty} = ₹{cost}\n"

    tax = total * 0.05
    final = total + tax

    bill_text += f"\nTax: ₹{tax}\nTotal: ₹{final}"

    st.success("Bill Generated ✅")
    st.text_area("🧾 Bill", bill_text, height=300)

    if st.button("💾 Save Bill"):
        if not os.path.exists("bills"):
            os.makedirs("bills")

        with open(f"bills/{bill_no}.txt", "w") as f:
            f.write(bill_text)

        st.success("Saved Successfully!")

# -------------------- SEARCH --------------------
st.markdown("## 🔍 Search Bill")
search = st.text_input("Enter Bill No")

if st.button("Search"):
    try:
        with open(f"bills/{search}.txt") as f:
            st.text(f.read())
    except:
        st.error("Not Found")

# -------------------- FOOTER --------------------
st.markdown('<div class="footer">✨ Made by Himanshu Shah ✨</div>', unsafe_allow_html=True)
