import streamlit as st
import base64

st.set_page_config(page_title="Smart Recipe Generator", page_icon="🍳", layout="wide")

# ---------- BACKGROUND ----------
def set_bg():
    with open(r"C:\Users\N venkateswara rao\OneDrive\Desktop\food.avif","rb") as f:
        data = f.read()
    encoded = base64.b64encode(data).decode()

    st.markdown(f"""
    <style>
    .stApp {{
        background-image: url("data:image/avif;base64,{encoded}");
        background-size: cover;
    }}

    .title {{
        text-align:center;
        font-size:55px;
        color:white;
        font-weight:bold;
    }}

    .card {{
        background:white;
        padding:20px;
        border-radius:15px;
        box-shadow:0px 4px 10px rgba(0,0,0,0.3);
        margin-top:20px;
    }}

    </style>
    """, unsafe_allow_html=True)

set_bg()

# ---------- TITLE ----------
st.markdown("<div class='title'>🍳 Smart Recipe Generator</div>", unsafe_allow_html=True)

st.write("### Select Ingredients")

# ---------- INGREDIENT BUTTONS ----------
ingredients = {
"Rice":"🍚",
"Onion":"🧅",
"Carrot":"🥕",
"Egg":"🥚",
"Potato":"🥔",
"Tomato":"🍅",
"Chicken":"🍗",
"Fish":"🐟"
}

selected = []

cols = st.columns(4)

i = 0
for item,icon in ingredients.items():

    if cols[i].button(f"{icon} {item}"):

        selected.append(item)

    i+=1
    if i==4:
        i=0

st.write("### Selected Ingredients")
st.write(selected)

# ---------- RECIPE RESULTS ----------

if selected:

    st.write("## Recipes You Can Cook")

    if "Rice" in selected:

        with st.expander("🍚 Vegetable Fried Rice"):

            st.image("https://images.unsplash.com/photo-1603133872878-684f208fb84b")

            st.write("### Ingredients")
            st.write("Rice, Onion, Carrot, Garlic, Soy Sauce")

            st.write("### Cooking Steps")

            st.write("1️⃣ Cook rice")
            st.write("2️⃣ Heat oil in pan")
            st.write("3️⃣ Add onion & carrot")
            st.write("4️⃣ Add cooked rice")
            st.write("5️⃣ Add soy sauce")
            st.write("6️⃣ Mix well")

    if "Egg" in selected:

        with st.expander("🥚 Egg Omelette"):

            st.image("https://images.unsplash.com/photo-1605475128023-9c2b7f9c2f7c")

            st.write("### Ingredients")
            st.write("Eggs, Onion, Salt")

            st.write("### Cooking Steps")

            st.write("1️⃣ Break eggs")
            st.write("2️⃣ Add onion & salt")
            st.write("3️⃣ Beat mixture")
            st.write("4️⃣ Cook on pan")

    if "Potato" in selected:

        with st.expander("🥔 Potato Curry"):

            st.image("https://images.unsplash.com/photo-1604908176997-431c90f7b4f1")

            st.write("### Ingredients")
            st.write("Potato, Onion, Tomato")

            st.write("### Cooking Steps")

            st.write("1️⃣ Heat oil")
            st.write("2️⃣ Add onions")
            st.write("3️⃣ Add potato")
            st.write("4️⃣ Add spices")
            st.write("5️⃣ Cook for 10 minutes")