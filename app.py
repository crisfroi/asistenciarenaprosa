from flask import Flask,request
from  flask import render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:admin@121.40.201.85/fingerprint'
db = SQLAlchemy(app)

@app.route('/')
def index():  # put application's code here
    APP_PATH = request.base_url

    return render_template("index.html", APP_PATH=APP_PATH)



if __name__ == '__main__':
    app.run()
