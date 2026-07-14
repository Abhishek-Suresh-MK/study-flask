from flask import Flask,render_template,session,url_for,make_response,request,flash
#added the session

app=Flask(__name__,template_folder='templates')
app.secret_key="Some_key"

@app.route('/',methods=['GET','POST'])
def hello():
    return render_template('index.html',message='Index')
#message is the default value "index would be shown as default" 


@app.route('/set_data')
def set_data():
    session['name']="abhishek"
    session['other']='hello_man'
    return render_template('index.html',message='session data set')
#in here session is used as a dictionary to store the name and other

#so i am going to retreive the stored data from the session"
@app.route('/get_data')
def get_data():
    if 'name' in session.keys() and 'other' in session.keys():
        data1=session['name']
        data2=session['other']
        return render_template('index.html',message=f"{data2} mr {data1}")
    else:
        return render_template('index.html',message="data not found")
#if we delete the stored session and use the get_data we will get error
@app.route('/delete_data')
def delete_data():
    session.clear()
    return render_template('index.html',message="data deleted sucessfully")

@app.route('/set_cookie')
def set_cookie():
    response=make_response(render_template("index.html",message="cookie is set"))
    response.set_cookie("cookie_name","value")
    return response

@app.route('/get_cookie')
def get_cookie():
    cookie_name=request.cookies['cookie_name']
    return render_template('index.html',message=cookie_name)
    
@app.route('/delete_cookie')
def delete_cookie():
    response=make_response(render_template("index.html",message="cookie is deleted"))
    response.set_cookie("cookie_name",expires=0)
    return response

@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='GET':
        return render_template('login.html')
    elif request.method=='POST':
        if request.form.get('id')=='admin' and  request.form.get('password')=='admin123':
            flash("successfull login")
            return render_template("index.html")
        else:
            flash("login failed")
            return render_template("index.html")

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)