from flask import Flask,render_template,redirect,url_for,request 

app=Flask(__name__,template_folder='templates')

@app.route('/')
def hello():
    first_name = 'John'
    second_name = 'Doe'
    price=[100,200,300,400,500]
    return render_template('index.html',first_name=first_name, second_name=second_name,price=price)
@app.route('/about')
def about():
    sample="mandan"
    return render_template('about.html',sample=sample)

@app.route('/redirect_endpoint')
def redirect_endpoint():
    return redirect(url_for('about'))

@app.template_filter('custom_filter')
def custom_filter(s):
    return ''.join(c.upper() if i%2==0 else c.lower() for i,c in enumerate(s))

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)