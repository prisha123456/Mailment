from flask_mail import Mail and Message
from flask import Flask

app = Flask(__name__)
app.config['MAIL_PORT'] = 587
app.config['MAIL_USERNAME'] = 'adithiplays@gmail.com'
app.config['MAIL_PASSWORD'] = 'ADITHIS$13'
app.config['MAIL_USE_TLS'] = TRUE

mail= Mail(app)

@app.route('/send')
def send_email():
  msg = Message("Hello!", recipients=['adithya.anantha.padmanaban@icloud.com','revathy.wallajabad@gmail.com'])
  msg.body = "Hello! This came from my flask application!"
  mail.send(msg)
  return "Email Sent~"
