from flask import Flask, render_template, request
import joblib
import numpy as np

popular_books = joblib.load(open('popular.joblib', 'rb'))
pt = joblib.load(open('pt.joblib', 'rb'))
books = joblib.load(open('books.joblib', 'rb'))
similarity_scores = joblib.load(open('similarity_scores', 'rb'))

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html",
                           book_name = list(popular_books['Book-Title'].values),
                           author = list(popular_books['Book-Author'].values),
                           image = list(popular_books['Image-URL-M'].values),
                           votes = list(popular_books['num_ratings'].values),
                           ratings = list(popular_books['avg_rating'].values) 
                           )

@app.route("/recommend")
def recommend_ui():
    return render_template("recommend.html")

@app.route("/recommend_books", methods = ['post'])
def recommend():
    user_input = request.form.get('user_input')
    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])), key = lambda x: x[1], reverse=True)[1:5]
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
    print(data)

    return render_template("recommend.html", data=data)

if __name__ == '__main__':
    app.run(debug=True)

