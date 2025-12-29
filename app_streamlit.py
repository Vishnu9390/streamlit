# import streamlit as st

# st.title(" Hostel Finder")
# st.write("Find hostels according to your budget in Hyderabad")

# hostels = [
#     {"name": "Sri Sai Hostel", "location": "Ameerpet", "rent": 5000},
#     {"name": "Lakshmi Boys Hostel", "location": "Kphb", "rent": 7000},
#     {"name": "Venkatesh Hostel", "location": "Jntuh", "rent": 6000},
#     {"name": "Krishna Hostel", "location": "Kphb", "rent": 4500},
# ]
# budget = st.number_input("Enter your maximum budget (₹)", min_value=1000, step=500)
# location = st.selectbox("Select location", ["Kphb", "Ameerpet", "Jntuh"])
# if st.button("Search Hostels"):
#     st.write("Searching hostels...")
#     results = []

#     for hostel in hostels:
#         if hostel["location"] == location and hostel["rent"] <= budget:
#             results.append(hostel)
#     if results:
#         st.success("Hostels found:")
#         for h in results:
#             st.write(f" {h['name']} — ₹{h['rent']}")
#     else:
#         st.error("No hostels found in this budget")



import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Streamlit Website",
    page_icon="🚀",
    layout="wide"
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🌐 Navigation")
page = st.sidebar.radio(
    "Go to",
    ["Home", "Features", "Use Cases", "Why Streamlit"]
)

# ---------------- HOME PAGE ----------------
if page == "Home":
    st.title("🚀 Welcome to Streamlit")
    st.subheader("Build powerful websites using only Python")

    col1, col2 = st.columns(2)

    with col1:
        st.write("""
        ### What is Streamlit?
        Streamlit helps you turn Python scripts into
        **interactive web apps** in minutes.
        """)

        st.button("Get Started", key="home_btn")

    with col2:
        st.write("""
        ### Why developers love it ❤️
        - No HTML / CSS
        - Fast development
        - Perfect for beginners
        """)

# ---------------- FEATURES PAGE ----------------
elif page == "Features":
    st.title("✨ Streamlit Features")

    st.markdown("""
    ✅ **Pure Python**  
    ✅ **Live auto-refresh**  
    ✅ **Built-in widgets**  
    ✅ **Data visualization**  
    ✅ **Easy deployment**
    """)

    st.info("Streamlit is designed for speed and simplicity.")

# ---------------- USE CASES PAGE ----------------
elif page == "Use Cases":
    st.title("🧠 Use Cases")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.success("📊 Data Dashboards")
        st.write("Analytics, charts, KPIs")

    with col2:
        st.success("🤖 ML Apps")
        st.write("Prediction & ML demos")

    with col3:
        st.success("🏠 Finder Apps")
        st.write("Hostel / Rent / Budget apps")

# ---------------- WHY STREAMLIT PAGE ----------------
elif page == "Why Streamlit":
    st.title("🔥 Why Choose Streamlit?")

    st.write("""
    Streamlit is perfect if:
    - You know Python
    - You want fast results
    - You hate frontend complexity
    """)

    if st.button("I like Streamlit 👍", key="like_btn"):
        st.success("Great choice! 🚀")
