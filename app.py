import streamlit as st
import pickle


model = pickle.load(open("model.pkl","rb"))
book_pivot = pickle.load(open("book_pivot.pkl","rb"))
book_name=pickle.load(open("books_name.pkl","rb"))


def recommend_book(book_name):

    book_id = book_pivot.index.get_loc(book_name)

    distances, suggestions = model.kneighbors(
        book_pivot.iloc[book_id,:].values.reshape(1,-1),
        n_neighbors=6
    )

    recommended_books = []

    for i in suggestions[0]:
        recommended_books.append(book_pivot.index[i])

    return recommended_books


st.title("Book Recommendation System")


selectedbook = st.selectbox(
    "Select a book",
    book_name
)


if st.button("Recommend"):

    result = recommend_book(selectedbook)
    st.subheader("Recommended Books")
    for book in result:
        st.write(book)