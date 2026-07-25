import streamlit as st
import pandas as pd
import os

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Book Bazaar",
    page_icon="📚",
    layout="wide"
)

# ---------------- LOAD DATA ----------------
books = pd.read_csv("data/books.csv")

# ---------------- SESSION ----------------
if "cart" not in st.session_state:
    st.session_state.cart = []
if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

# ---------------- SIDEBAR ----------------
st.sidebar.title("📚 Book Bazaar")
st.sidebar.write(f"🛒 Cart Items: {len(st.session_state.cart)}")

menu = st.sidebar.radio(
    "Navigation",
    [
        "🏠 Home",
        "📖 Browse Books",
        "❤️ Wishlist",
        "🛒 Cart",
        "➕ Sell Book",
        "📞 Contact"
    ]
)

# ---------------- HOME ----------------
if menu == "🏠 Home":

    st.markdown(
        """
        <h1 style='text-align:center; color:#2E86C1;'>
        📚 Book Bazaar
        </h1>
        """,
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <h4 style='text-align:center;'>
        Buy and Sell Used Books at Affordable Prices
        </h4>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📚 Books Available", "100+")

    with col2:
        st.metric("👨‍🎓 Happy Students", "500+")

    with col3:
        st.metric("💰 Money Saved", "₹50,000+")

    st.divider()

    st.subheader("✨ Why Choose Book Bazaar?")

    st.write("✅ Buy Books at Low Prices")
    st.write("✅ Sell Your Old Books")
    st.write("✅ Save Money")
    st.write("✅ Help Other Students")

    st.divider()
    st.info("📢 Use the sidebar to explore more features.")

# ---------------- BROWSE BOOKS ----------------
elif menu == "📖 Browse Books":

    st.title("📖 Browse Books")
    st.write("### 📚 Available Books")

    # Search
    search = st.text_input("🔍 Search Book")

    # Branch Filter
    branches = ["All"] + sorted(books["branch"].unique().tolist())
    selected_branch = st.selectbox("🏫 Select Branch", branches)

    # Semester Filter
    semesters = ["All"] + sorted(books["semester"].unique().tolist())
    selected_semester = st.selectbox("📖 Select Semester", semesters)

    # Sort Option
    sort_option = st.selectbox(
        "💰 Sort Price",
        ["Default", "Low to High", "High to Low"]
    )

    # Filtering
    filtered_books = books.copy()

    if search:
        filtered_books = filtered_books[
            filtered_books["title"].str.contains(search, case=False)
        ]

    if selected_branch != "All":
        filtered_books = filtered_books[
            filtered_books["branch"] == selected_branch
        ]

    if selected_semester != "All":
        filtered_books = filtered_books[
            filtered_books["semester"] == selected_semester
        ]

    if sort_option == "Low to High":
        filtered_books = filtered_books.sort_values(by="price")

    elif sort_option == "High to Low":
        filtered_books = filtered_books.sort_values(
            by="price",
            ascending=False
        )

    # Display Books
    if filtered_books.empty:
        st.warning("❌ No books found.")
    else:
        for index, book in filtered_books.iterrows():

            col1, col2 = st.columns([1, 3])

            with col1:
                image_path = os.path.join("images", book["image"])

                if os.path.exists(image_path):
                    st.image(image_path, width=150)
                else:
                    st.warning("Image Not Found")

            with col2:
                st.subheader(book["title"])
                st.write(f"👨‍🏫 **Author:** {book['author']}")
                st.write(f"💰 **Price:** ₹{book['price']}")
                st.write(f"🏫 **Branch:** {book['branch']}")
                st.write(f"📖 **Semester:** {book['semester']}")
                st.write("⭐ Rating: 4.8/5")
                st.caption("💬 Review: Excellent book for students. Highly recommended!")

                if st.button("🛒 Add to Cart", key=f"cart_{index}"):
                    st.session_state.cart.append(book)
                    st.success(f"✅ {book['title']} added to cart!")

                if st.button("❤️ Add to Wishlist", key=f"wish_{index}"):
                    st.session_state.wishlist.append(book)
                    st.success(f"{book['title']} added to wishlist!")

            st.divider()

# ---------------- CART ----------------
elif menu == "🛒 Cart":

    st.title("🛒 My Cart")

    if len(st.session_state.cart) == 0:
        st.info("🛍️ Your cart is empty.")
    else:
        total = 0

        for index, book in enumerate(st.session_state.cart):

            col1, col2 = st.columns([1, 3])

            with col1:
                image_path = os.path.join("images", book["image"])

                if os.path.exists(image_path):
                    st.image(image_path, width=120)

            with col2:
                st.subheader(book["title"])
                st.write(f"👨‍🏫 **Author:** {book['author']}")
                st.write(f"💰 **Price:** ₹{book['price']}")

                if st.button("🗑 Remove", key=f"remove_{index}"):
                    st.session_state.cart.pop(index)
                    st.rerun()

            total += book["price"]

            st.divider()

        st.success(f"💵 Total Price : ₹{total}")

        if st.button("🛒 Buy Now"):
            st.balloons()
            st.success("🎉 Order Placed Successfully!")
            st.session_state.cart = []
            st.rerun()

# ---------------- WISHLIST ----------------
elif menu == "❤️ Wishlist":

    st.title("❤️ My Wishlist")

    if len(st.session_state.wishlist) == 0:
        st.info("🤍 Your wishlist is empty.")
    else:
        for index, book in enumerate(st.session_state.wishlist):

            col1, col2 = st.columns([1, 3])

            with col1:
                image_path = os.path.join("images", book["image"])
                if os.path.exists(image_path):
                    st.image(image_path, width=120)

            with col2:
                st.subheader(book["title"])
                st.write(f"👨‍🏫 **Author:** {book['author']}")
                st.write(f"💰 **Price:** ₹{book['price']}")

                if st.button("🛒 Add to Cart", key=f"wish_cart_{index}"):
                    st.session_state.cart.append(book)
                    st.success("Book Added to Cart!")
                    st.rerun()

                if st.button("❌ Remove", key=f"wish_remove_{index}"):
                    st.session_state.wishlist.pop(index)
                    st.rerun()

            st.divider()

# ---------------- SELL BOOK ----------------
elif menu == "➕ Sell Book":

    st.title("➕ Sell Book")

    st.info("🚧 This feature will be available soon.")

    st.text_input("📖 Book Name")
    st.text_input("👨‍🏫 Author")
    st.number_input("💰 Price", min_value=0)

    if st.button("📤 Submit"):
        st.success("✅ Your request has been submitted.")

# ---------------- CONTACT ----------------
elif menu == "📞 Contact":

    st.title("📞 Contact Us")

    st.write("📧 Email : bookbazaar@gmail.com")
    st.write("📱 Phone : +91 9876543210")
    st.write("📍 Address : Nashik, Maharashtra")

    st.divider()

    st.success("🙏 Thank you for using Book Bazaar!")