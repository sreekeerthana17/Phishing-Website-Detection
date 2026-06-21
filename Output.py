from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/', methods=['GET', 'POST'])
def check():

    url = request.form['url']

    phishing_words = ['login', 'verify', 'free', 'secure']

    if any(word in url.lower() for word in phishing_words):
        return render_template('phishing.html', url=url)

    return render_template('legitimate.html', url=url)

if __name__ == '__main__':
    app.run(debug=True)