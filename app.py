from flask import Flask,render_template,url_for, request, flash,redirect
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

app.config['SECRET_KEY']='contact_me'

app.config['SQLALCHEMY_DATABASE_URI']= 'sqlite:///portfolio.db'

db = SQLAlchemy(app)

class Contact(db.Model):
  
   id = db.Column(db.Integer, primary_key=True)
   name = db.Column(db.String(100),nullable=False)
   email = db.Column(db.String(150),nullable=False)
   subject = db.Column(db.String(200), nullable=False)
   message = db.Column(db.Text, nullable=False)


@app.route("/")
def home():
  return render_template("home.html")

@app.route("/about")
def about():
  return render_template("about.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
   if request.method == "POST":
      name = request.form.get("name")
      email = request.form.get("email")
      subject = request.form.get("subject")
      message = request.form.get("message")

      new_contact = Contact(
        name=name,
        email=email,
        subject=subject,
        message=message
      )

      db.session.add(new_contact)
      db.session.commit()
      flash("Your message has been submitted successfully!")
      return redirect(url_for("contact"))

   return render_template("contact.html")

@app.route("/view-contact")
def view_message():
    messages = Contact.query.all()
    return render_template("view.html", messages=messages)
     
     

if __name__ == "__main__":
  with app.app_context():
    db.create_all()
 
  app.run(debug=True)