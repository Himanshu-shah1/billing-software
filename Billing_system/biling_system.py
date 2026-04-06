import streamlit as st
import random
import os

st.set_page_config(page_title="Billing Software Pro", layout="wide")

# ------------------ SESSION STATE ------------------
if "medical_items" not in st.session_state:
    st.session_state.medical_items = {"Sanitizer": 2, "Mask": 5}

if "grocery_items" not in st.session_state:
    st.session_state.grocery_items = {"Rice": 10, "Oil": 10}

if "cold_items" not in st.session_state:
    st.session_state.cold_items = {"Coke": 10, "Sprite": 10}

# ------------------ CSS (PRO UI + ANIMATION) ------------------
st.markdown("""
<style>
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}
.main {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    border-radius: 20px;
    padding: 20px;
}

/* TITLE POP ANIMATION */
.title {
    text-align:center;
    font-size:45px;
    font-weight:bold;
    color:white;
    animation: pop 1s ease;
}
@keyframes pop {
    0% {transform: scale(0);}
    100% {transform: scale(1);}
}

/* CARD */
.card {
    padding:15px;
    border-radius:15px;
    background: rgba(255,255,255,0.1);
    margin-bottom:10px;
}

/* BUTTON */
.stButton>button {
    background:#00c9a7;
    color:white;
    border-radius:10px;
}

/* FOOTER SLIDE */
.footer {
    position: fixed;
    bottom: 0;
    width: 100%;
    text-align: center;
    color: white;
    font-size: 18px;
    animation: slide 12s linear infinite;
}
@keyframes slide {
    0% {transform: translateX(-100%);}
    100% {transform: translateX(100%);}
}
</style>
""", unsafe_allow_html=True)

# ------------------ TITLE ------------------
st.markdown('<div class="title">🧾 Billing Software Pro</div>', unsafe_allow_html=True)

# ------------------ CUSTOMER ------------------
st.subheader("Customer Details")
col1, col2, col3 = st.columns(3)

with col1:
    name = st.text_input("Name")

with col2:
    phone = st.text_input("Phone")

with col3:
    bill_no = st.text_input("Bill No", value=str(random.randint(1000,9999)))

# ------------------ FUNCTION TO HANDLE ITEMS ------------------
def manage_items(title, session_key):
    st.markdown(f"### {title}")
    items = st.session_state[session_key]

    # DISPLAY ITEMS
    for item, price in list(items.items()):
        col1, col2, col3 = st.columns([3,2,1])

        with col1:
            new_name = st.text_input(f"{item}", value=item, key=f"name_{item}")

        with col2:
            new_price = st.number_input("Price", value=price, key=f"price_{item}")

        with col3:
            if st.button("❌", key=f"del_{item}"):
                del items[item]
                st.rerun()

        # EDIT
        if new_name != item:
            items[new_name] = items.pop(item)

        items[new_name] = new_price

    # ADD NEW ITEM
    st.markdown("#### ➕ Add New Item")
    new_item = st.text_input(f"New {title} Item", key=f"new_{session_key}")
    new_price = st.number_input("Price", key=f"price_new_{session_key}")

    if st.button(f"Add {title} Item"):
        if new_item:
            items[new_item] = new_price
            st.success(f"{new_item} Added!")
            st.rerun()

# ------------------ PRODUCTS ------------------
col1, col2, col3 = st.columns(3)

with col1:
    manage_items("Medical", "medical_items")

with col2:
    manage_items("Grocery", "grocery_items")

with col3:
    manage_items("Cold Drinks", "cold_items")

# ------------------ QUANTITY ------------------
st.subheader("Enter Quantity")

quantities = {}

for category in ["medical_items", "grocery_items", "cold_items"]:
    for item in st.session_state[category]:
        quantities[item] = st.number_input(f"{item} Qty", min_value=0)

# ------------------ CALCULATE ------------------
if st.button("💰 Generate Bill"):
    total = 0
    bill_text = f"Bill No: {bill_no}\n{name}\n{phone}\n\n"

    for category in ["medical_items", "grocery_items", "cold_items"]:
        for item, price in st.session_state[category].items():
            qty = quantities[item]
            if qty > 0:
                cost = qty * price
                total += cost
                bill_text += f"{item} x{qty} = ₹{cost}\n"

    tax = total * 0.05
    grand_total = total + tax

    bill_text += f"\nTax: ₹{tax}"
    bill_text += f"\nTotal: ₹{grand_total}"

    st.success("Bill Generated 🎉")
    st.text_area("🧾 Bill", bill_text, height=300)

    # SAVE
    if st.button("Save Bill"):
        if not os.path.exists("bills"):
            os.makedirs("bills")

        with open(f"bills/{bill_no}.txt", "w") as f:
            f.write(bill_text)

        st.success("Saved Successfully!")

# ------------------ SEARCH ------------------
st.subheader("🔍 Search Bill")
search = st.text_input("Enter Bill No")

if st.button("Search Bill"):
    try:
        with open(f"bills/{search}.txt") as f:
            st.text(f.read())
    except:
        st.error("Not Found")

# ------------------ FOOTER ------------------
st.markdown('<div class="footer">✨ Made by Himanshu Shah ✨</div>', unsafe_allow_html=True)
