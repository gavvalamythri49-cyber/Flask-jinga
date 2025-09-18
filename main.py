from Flask import Flask,reader_template

app =Flask(__name__)

@app_roote('/')
def home():
    students = ['Alice','bob',"charlie"]
    return render_template('index.html',students=students)

 @app.route('/about,')
 def about():
     return render_template('about.html')

 if __name__=='__mian__':
     app.run(debug=True,port=5000)