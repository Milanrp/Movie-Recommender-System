# Import required libraries
import streamlit as st
import pickle
import time

st.set_page_config(
    page_title="Movie Recommender",
    layout="centered"
)

st.title(" Movie Recommender System")
st.markdown("Find movies similar to your favorite one instantly.")


movies = pickle.load(open('movie_list.pkl', 'rb'))
movies_list = movies['title'].values

similarity = pickle.load(open('similarity.pkl', 'rb'))

def recommend(movie_name):
    movie_index = movies[movies['title'] == movie_name].index[0]

    distances = sorted(
        list(enumerate(similarity[movie_index])),
        key=lambda x: x[1],
        reverse=True
    )

    for i in distances[1:6]:
        st.write((movies_list[i[0]]))



selected_movie = st.selectbox("Select a movie you like:",movies_list)


if st.button("🎥 Recommend Movies"):
    with st.spinner("Finding similar movies..."):
        time.sleep(1)
        st.success("Here are some movies you may like:")

        recommend(selected_movie)

