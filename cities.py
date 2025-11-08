from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('home.html')

@app.route('/kyiv')
def kyiv():
    return render_template('kyiv.html')

@app.route('/lviv')
def lviv():
    return render_template('lviv.html')


app.add_url_rule("/", "index", index)
if __name__ == '__main__' :
    app.run()