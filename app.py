import streamlit as st
import pickle
import numpy as np

# Load files
import joblib

pt = joblib.load('pt.pkl')
similarity_scores = joblib.load('similarity.pkl')

# Title
st.title("📚 Book Recommendation System")

st.success("AI-powered book suggestions")

st.write("Get book recommendations instantly!")

# Optional Image
st.image(
    "https://images.unsplash.com/photo-1512820790803-83ca734da794",
    width=700
)

# Dropdown list
book_list = pt.index.values

selected_book = st.selectbox(
    "Select a Book",
    book_list
)

# Recommendation Function
def recommend(book_name):

    index = np.where(
        pt.index == book_name
    )[0][0]

    similar_items = sorted(
        list(enumerate(
            similarity_scores[index]
        )),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommended_books = []

    for i in similar_items:
        recommended_books.append(
            pt.index[i[0]]
        )

    return recommended_books


# Recommend Button
if st.button("Recommend"):

    recommendations = recommend(
        selected_book
    )

    st.subheader(
        "Recommended Books:"
    )

    for book in recommendations:
        st.write(book)