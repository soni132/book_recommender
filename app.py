import streamlit as st
import pickle
import numpy as np

# Load files
popular_df = pickle.load(open('popular.pkl', 'rb'))
pt = pickle.load(open('pt.pkl', 'rb'))
books = pickle.load(open('books.pkl', 'rb'))
similarity_score = pickle.load(open('similarity_scores.pkl', 'rb'))

st.set_page_config(
    page_title="Book Recommender System",
    page_icon="📚",
    layout="wide"
)


def recommend(book_name):
    data = []

    try:
        index = np.where(pt.index == book_name)[0][0]
    except IndexError:
        return []

    similar_items = sorted(
        list(enumerate(similarity_score[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    for i in similar_items:

        temp_df = books[books['Book-Title'] == pt.index[i[0]]]

        item = [
            temp_df.drop_duplicates('Book-Title')['Book-Title'].values[0],
            temp_df.drop_duplicates('Book-Title')['Book-Author'].values[0],
            temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values[0]
        ]

        data.append(item)

    return data


# Sidebar
page = st.sidebar.radio(
    "Navigation",
    ["Home", "Recommend Books"]
)

# HOME PAGE
if page == "Home":

    st.title("📚 Book Recommender System")
    st.subheader("Top 50 Popular Books")

    cols = st.columns(5)

    for i in range(min(len(popular_df), 50)):

        with cols[i % 5]:

            st.image(
                popular_df['Image-URL-M'].values[i],
                use_container_width=True
            )

            st.markdown(
                f"**{popular_df['Book-Title'].values[i]}**"
            )

            st.caption(
                popular_df['Book-Author'].values[i]
            )

            st.write(
                f"⭐ {round(popular_df['avg-rating'].values[i], 2)}"
            )

            st.write(
                f"👥 {popular_df['num-rating'].values[i]} ratings"
            )

# RECOMMEND PAGE
elif page == "Recommend Books":

    st.title("📖 Book Recommendation")

    selected_book = st.selectbox(
        "Choose a Book",
        pt.index.values
    )

    if st.button("Recommend"):

        recommendations = recommend(selected_book)

        if len(recommendations) == 0:
            st.error("Book not found!")
        else:

            cols = st.columns(5)

            for col, book in zip(cols, recommendations):

                with col:

                    st.image(
                        book[2],
                        use_container_width=True
                    )

                    st.markdown(
                        f"**{book[0]}**"
                    )

                    st.caption(
                        book[1]
                    )