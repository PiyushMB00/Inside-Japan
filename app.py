from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/culture')
def culture():
    return render_template('culture.html')

@app.route('/history')
def history():
    return render_template('history.html')

@app.route('/technology')
def technology():
    return render_template('technology.html')

@app.route('/education')
def education():
    return render_template('education.html')

@app.route('/daily-life')
def daily_life():
    return render_template('daily-life.html')

@app.route('/japanese-language')
def japanese_language():
    return render_template('japanese-language.html')

@app.route('/explore-japan')
def explore_japan():
    return render_template('explore-japan.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
