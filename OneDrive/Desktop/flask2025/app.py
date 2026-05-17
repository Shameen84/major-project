from flask import Flask , render_template
from flask_sqlalchemy import SQLALchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] 


@app.route('/')
def home():
    return render_template('index.html')
    
@app.route('/product')
def product():
    return "This is the product page"    

if __name__=="__main__":
    app.run(debug=True)
    