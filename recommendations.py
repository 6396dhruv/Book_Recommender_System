import numpy as np
import pandas as pd
import joblib
books = pd.read_csv("Books.csv")
users = pd.read_csv("Users.csv")
ratings = pd.read_csv("Ratings.csv")

books.head()

users.head()

ratings.head()

books.shape

users.shape

ratings.shape

books.isnull().sum()

users.isnull().sum()

ratings.isnull().sum()

books.duplicated().sum()

books.info()

books.describe()

#i will display the top 50 books with highest average ratings consider only those books which get minimum of 250 votes
# for this i will merge the books and ratings columns on basis of ISBN column

ratings_name = ratings.merge(books, on= 'ISBN')

ratings_name.shape

ratings_name

# in this i grouped the book title with book rating to check the count of rating in each book 
rating_df= ratings_name.groupby('Book-Title').count()['Book-Rating'].reset_index()
rating_df.rename(columns = {'Book-Rating':'num_ratings'}, inplace=True)

rating_df

# now i will make similar dataframe that have two columns contains first title name and second average ratings

avg_df = ratings_name.groupby('Book-Title')['Book-Rating'].mean().reset_index()
avg_df.rename(columns={'Book-Rating':'avg_rating'}, inplace=True)

avg_df

popular_books = rating_df.merge(avg_df, on= 'Book-Title')

popular_books

# i will keep only those books num ratings greater than 250
popular_books= popular_books[popular_books['num_ratings']>=250].sort_values('avg_rating', ascending=False).head(50)

popular_books

popular_books= popular_books.merge(books, on= "Book-Title").drop_duplicates('Book-Title')[['Book-Title', 'Book-Author', 'Image-URL-M', 'num_ratings', 'avg_rating']]

popular_books['Image-URL-M'][0]

popular_books

joblib.dump(popular_books, open('popular.joblib', 'wb'))

ratings_name

# i will filter the user on the basis of user id which give ratings more than 200 basically they are knowledgable

x = ratings_name.groupby('User-ID').count()['Book-Rating']>200

x[x].index

knowledgeble = x[x].index

filtered_ratings= ratings_name[ratings_name['User-ID'].isin(knowledgeble)]

filtered_ratings

# now i will filter on the basis of books which have no of ratings more than 50

y = filtered_ratings.groupby('Book-Title').count()['Book-Rating']>=50

y[y]

famous_books = y[y].index

filtered_ratings[filtered_ratings['Book-Title'].isin(famous_books)]

final_ratings = filtered_ratings[filtered_ratings['Book-Title'].isin(famous_books)]

final_ratings

pt = final_ratings.pivot_table(index= 'Book-Title', columns = 'User-ID', values= 'Book-Rating')

pt.fillna(0, inplace=True)

pt

from sklearn.metrics.pairwise import cosine_similarity

similarity_scores = cosine_similarity(pt)

similarity_scores.shape

def recommend(book_name):
    index = np.where(pt.index == book_name)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key = lambda x: x[1], reverse=True)[1:6]
    data = []
    for i in similar_items:
        # print(pt.index[i[0]])
        item= []
        temp= books[books['Book-Title'] == pt.index[i[0]]]
        # item.append(temp.drop_duplicates('Book-Title')['Book-Title'])
        # item.append(temp.drop_duplicates('Book-Title')['Book-Author'])
        # item.append(temp.drop_duplicates('Book-Title')['Image-URL-M'])
        # use extend instead of append because list will convert into 2d list if i use append
        item.extend(list(temp.drop_duplicates('Book-Title')['Book-Title']))
        item.extend(list(temp.drop_duplicates('Book-Title')['Book-Author']))
        item.extend(list(temp.drop_duplicates('Book-Title')['Image-URL-M']))

        data.append(item)
    return data

joblib.dump(pt, open("pt.joblib", 'wb'))
joblib.dump(books, open("books.joblib", 'wb'))
joblib.dump(similarity_scores, open("similarity_scores", 'wb'))


# to fetch the inex of book title
# np.where(pt.index == 'Zoya')[0][0]

# # sorting on the basis of scores
# sorted(list(enumerate(similarity_scores[0])), key = lambda x: x[1], reverse=True)[1:6]

recommend('Year of Wonders')

# pt.index[545]





