Book Recommendation System

 #Live Demo:
Try the app here:
https://bookrecommendersystembyleelamajji-gtrvwhephuqudsri27ibkp.streamlit.app/

##  Project Description
This project recommends books based on user ratings using Machine Learning.
The system uses *Collaborative Filtering* to find similar books. When a user selects a book, the model finds books with similar user interaction patterns and recommends related books.

## Tech Stack
- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
- SciPy
- Pickle
##  How it works
1. Data collection from book ratings dataset
2. Data cleaning and preprocessing
3. Creation of user-book pivot matrix
4. Conversion into sparse matrix (CSR)
5. Training a Nearest Neighbors model
6. Model saved using Pickle
7. Streamlit application takes book input
8. Model finds similar books and displays recommendations

##  Files in this project
- app.py → Streamlit application
- book_pivot.pkl → User-book rating matrix
- model.pkl → Trained NearestNeighbors ML model
- books_name.pkl → List of available book names
- requirements.txt → Project dependencies
- 
## 🎯 Features
- Recommend similar books
- User-friendly Streamlit interface
- Fast book search and recommendation
- Machine Learning based suggestions
- Collaborative filtering recommendation system

## Algorithm Used
*Item-Based Collaborative Filtering*
- Uses Nearest Neighbors algorithm
- Finds similarity between books based on user ratings
- Uses cosine distance to measure similarity

## 🛠️ Deployment
Deployed using Streamlit Cloud.
