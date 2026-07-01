from flask import Flask
app = Flask(__name__)


def bharath():
    return ("please subscribe")
app.add_url_rule('/bharath','bharath',bharath)

if __name__=='__main__':
    app.run(debug=True)
