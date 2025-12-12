import streamlit as st
import sqlite3
import uuid

# ----------------------------
# Database setup
# ----------------------------
conn = sqlite3.connect('bundle_portal.db', check_same_thread=False)
c = conn.cursor()

# Create table if not exists
c.execute('''
CREATE TABLE IF NOT EXISTS purchases (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    bundle TEXT,
    price REAL,
    receipt TEXT
)
''')
conn.commit()

# ----------------------------
# App title and description
# ----------------------------
st.set_page_config(page_title="GA CONSULT Data Bundle Portal", page_icon="📶", layout="centered")
st.markdown("""
<style>
body {background-color: #f0f2f6;}
h1 {color: #0d47a1; text-align:center;}
.stButton>button {background-color:#ffcc00; color:black; font-weight:bold;}
</style>
""", unsafe_allow_html=True)

st.title("📶 GA CONSULT Data Bundle Portal")
st.write("Fill in your info, select a bundle, and pay via Paystack!")

# ----------------------------
# User input
# ----------------------------
name = st.text_input("Your Name")
phone = st.text_input("Phone Number")

bundle_options = {
    "1GB": 6,
    "2GB": 12,
    "3GB": 18,
    "4GB": 24
}

bundle = st.selectbox("Select Data Bundle", list(bundle_options.keys()))
price = bundle_options[bundle]

# ----------------------------
# Generate receipt
# ----------------------------
if st.button("Generate Receipt & Pay"):
    if not name or not phone:
        st.warning("Please enter your Name and Phone Number!")
    else:
        receipt = str(uuid.uuid4())[:8]  # unique short receipt
        c.execute("INSERT INTO purchases (name, phone, bundle, price, receipt) VALUES (?, ?, ?, ?, ?)",
                  (name, phone, bundle, price, receipt))
        conn.commit()

        st.success(f"Receipt Generated: **{receipt}**")
        st.info(f"Bundle: {bundle} | Price: ¢{price}")

        # Paystack link
        paystack_link = f"https://paystack.shop/pay/t4a06k116m?amount={price*100}&reference={receipt}&email=test@example.com"

        st.markdown(f'<a href="{paystack_link}" target="_blank"><button>Pay Now</button></a>', unsafe_allow_html=True)

# ----------------------------
# Admin / view data (optional)
# ----------------------------
# ----------------------------
# Admin / Secured View Data
# ----------------------------
st.markdown("---")
st.subheader("🔐 Admin Access")

admin_pin = st.text_input("Enter Admin PIN", type="password")

if st.button("Login as Admin"):
    if admin_pin == "gerald#123":
        st.success("Admin access granted!")

        with st.expander("📋 View Purchases"):
            c.execute("SELECT * FROM purchases ORDER BY id DESC")
            rows = c.fetchall()
            if rows:
                for r in rows:
                    st.write(f"ID: {r[0]} | Name: {r[1]} | Phone: {r[2]} | Bundle: {r[3]} | Price: ¢{r[4]} | Receipt: {r[5]}")
            else:
                st.info("No purchases yet.")
    else:
        st.error("Incorrect PIN! Access denied.")
