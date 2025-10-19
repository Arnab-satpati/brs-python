from flask import Flask, render_template, request
import pickle as pickel
import numpy as np

app = Flask(__name__)
books = pickel.load(open('Books.pkl', 'rb'))
Pivot = pickel.load(open('Pivot.pkl', 'rb'))
similarity_score = pickel.load(open('similarity_score.pkl', 'rb'))

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/recommend_books', methods=['GET', 'POST'])
def recommend():
    user_input = request.form.get('book_title')
    index = np.where(Pivot.index == user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_score[index])), key=lambda x: x[1], reverse=True)[1:6]
    
    recommended_books = []
    for i in similar_items:
        book_info = books[books['Book-Title'] == Pivot.index[i[0]]].iloc[0]
        recommended_books.append({
            'title': book_info['Book-Title'],
            'author': book_info['Book-Author'],
            'image_url': book_info['Image-URL-M']
        })
    
    return render_template('recommend.html', recommended_books=recommended_books)

if __name__ == '__main__':
    app.run(debug=True)
