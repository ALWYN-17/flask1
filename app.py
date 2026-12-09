from flask import Flask,render_template
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///todo.db"
db=SQLAlchemy(app)

#model for displaying
class Todo(db.Model):
    id=db.Column(db.String(300),primary_key=True)
    content=db.Column(db.String(300),nullable=False)
    date_created=db.Column(db.DateTime,default=datetime.now())

    def __repr__(self):
        return "<TASK %r>" % self.id

@app.route("/",methods=["POST","GET"])
def index():
    return render_template("index.html")

if __name__=="__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)