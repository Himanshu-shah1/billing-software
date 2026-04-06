import streamlit as st
import random
import os
import time

# ------------------ Page Config ------------------
st.set_page_config(page_title="Smart Billing", layout="wide")

# ------------------ Advanced CSS ------------------
st.markdown("""
<style>

/* Background */
body {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
}

/* Glass Card */
.main {
    background: rgba(255,255,255,0.08);
    backdrop-filter: blur(15px);
    border-radius: 20px;
    padding: 20px;
    animation: fadeIn 1s ease-in-out;
}

/* Title */
.title {
    text-align:center;
    font-size:40px;
    font-weight:bold;
    color:white;
    animation: slideDown 1s ease;
}

/* Section Card */
.card {
    background: rgba(255,255,255,0.1);
    padding:20px;
    border-radius:15px;
    transition: 0.3s;
}
.card:hover {
    transform: translateY(-10px) scale(1.02);
    box-shadow: 0px 10px 30px rgba(0,0,0,0.4);
}

/* Button */
.stButton>button {
    background: linear-gradient(45deg, #ff416c, #ff4b2b);
    color:white;
    border:none;
    border-radius:25px;
    padding:10px 20px;
    font-weight:bold;
    transition: 0.3s;
}
.stButton>button:hover {
    transform: scale(1.1);
}

/* Animations */
@keyframes fadeIn {
    from {opacity:0;}
    to {opacity:1;}
}
@keyframes slideDown {
    from {transform:translateY(-50px); opacity:0;}
    to {transform:translateY(0); opacity:1;}
}
@keyframes pulse {
    0% {transform: scale(1);}
    50% {transform: scale(1.05);}
    100% {transform: scale(1);}
}

/* Loader */
.loader {
  border: 6px solid #f3f3f3;
  border-top: 6px solid #ff4b2b;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  animation: spin 1s linear infinite;
  margin:auto;
}
@keyframes spin {
  100% { transform: rotate(360deg); }
}

</style>
""", unsafe_allow_html=True)

# ------------------ Title ------------------
st.markdown('<div class="title">🧾 Smart Billing Dashboard</div>', unsafe_allow_html=True)

# ------------------ Customer Section ------------------
st.markdown("### 👤 Customer Details")
col1, col2, col3 = st.columns(3)

with col1:
    c_name = st.text_input("Customer Name")

with col2:
    c_phone = st.text_input("Phone Number")

with col3:
    bill_no = st.text_input("Bill No", value=str(random.randint(1000, 9999)))

# ------------------ Product Sections ------------------
st.markdown("## 🛒 Products")

col1, col2, col3 = st.columns(3)

# Medical
with col1:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("💊 Medical")
    sanitizer = st.number_input("Sanitizer", min_value=0)
    mask = st.number_input("Mask", min_value=0)
    gloves = st.number_input("Gloves", min_value=0)
    dettol = st.number_input("Dettol", min_value=0)
    newsprin = st.number_input("Newsprin", min_value=0)
    thermal = st.number_input("Thermal Gun", min_value=0)
    st.markdown('</div>', unsafe_allow_html=True)

# Grocery
with col2:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🥦 Grocery")
    rice = st.number_input("Rice", min_value=0)
    oil = st.number_input("Food Oil", min_value=0)
    wheat = st.number_input("Wheat", min_value=0)
    daal = st.number_input("Daal", min_value=0)
    flour = st.number_input("Flour", min_value=0)
    maggi = st.number_input("Maggi", min_value=0)
    st.markdown('</div>', unsafe_allow_html=True)

# Cold Drinks
with col3:
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.subheader("🥤 Cold Drinks")
    sprite = st.number_input("Sprite", min_value=0)
    limka = st.number_input("Limka", min_value=0)
    mazza = st.number_input("Mazza", min_value=0)
    coke = st.number_input("Coke", min_value=0)
    fanta = st.number_input("Fanta", min_value=0)
    mountain = st.number_input("Mountain Dew", min_value=0)
    st.markdown('</div>', unsafe_allow_html=True)

# ------------------ Calculate ------------------
if st.button("🚀 Generate Bill"):

    st.markdown('<div class="loader"></div>', unsafe_allow_html=True)
    time.sleep(1)

    medical_total = (sanitizer*2 + mask*5 + gloves*12 + dettol*30 + newsprin*5 + thermal*15)
    grocery_total = (rice*10 + oil*10 + wheat*10 + daal*6 + flour*8 + maggi*5)
    cold_total = (sprite*10 + limka*10 + mazza*10 + coke*10 + fanta*10 + mountain*10)

    medical_tax = medical_total * 0.05
    grocery_tax = grocery_total * 0.05
    cold_tax = cold_total * 0.1

    total_bill = medical_total + grocery_total + cold_total + medical_tax + grocery_tax + cold_tax

    st.success("✅ Bill Generated Successfully!")

    # Animated Result Card
    st.markdown('<div class="card" style="animation:pulse 1s infinite;">', unsafe_allow_html=True)

    st.markdown(f"""
    ### 💵 Bill Summary
    - Medical: ₹{medical_total}
    - Grocery: ₹{grocery_total}
    - Cold Drinks: ₹{cold_total}

    #### 🧾 Taxes
    - Medical Tax: ₹{medical_tax}
    - Grocery Tax: ₹{grocery_tax}
    - Cold Drinks Tax: ₹{cold_tax}

    ## 🧾 Total Bill: ₹{total_bill}
    """)

    st.markdown('</div>', unsafe_allow_html=True)

    # Save
    if st.button("💾 Save Bill"):
        if not os.path.exists("bills"):
            os.makedirs("bills")

        with open(f"bills/{bill_no}.txt", "w") as f:
            f.write(f"Customer: {c_name}\nPhone: {c_phone}\nTotal: ₹{total_bill}")

        st.success("Saved Successfully!")

# ------------------ Search ------------------
st.markdown("## 🔍 Search Bill")

search = st.text_input("Enter Bill Number")

if st.button("Search Bill"):
    try:
        with open(f"bills/{search}.txt") as f:
            st.code(f.read())
    except:
        st.error("❌ Bill Not Found")
