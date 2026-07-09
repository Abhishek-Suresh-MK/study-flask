from flask import Flask,render_template,redirect,url_for,request,Response
import pandas as pd

app=Flask(__name__,template_folder='templates')

@app.route('/',methods=['GET','POST'])
def hello():
    if request.method=='GET':
        return render_template('index.html')
    elif request.method=="POST":
        id = request.form.get('id')
        password = request.form.get('password')
        if id=="admin" and password=="admin123":
            return "Successfully logged in"
        else:
            return "Invalid credentials"
@app.route('/about')
def about():
    sample="mandan"
    return render_template('about.html',sample=sample)

@app.route('/redirect_endpoint',methods=['GET','POST'])
def redirect_endpoint():
    return redirect(url_for('about'))

@app.route('/file_upload', methods=['GET','POST'])
def file_upload():
    if request.method == 'GET':
        return render_template('index.html')
    if request.method == 'POST':
        file = request.files['file']
        if file.content_type=='text/plain':
            return file.read().decode()
        elif file.content_type=='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' or file.content_type=='application/vnd.ms-excel':
            df=pd.read_excel(file)
            return df.to_html()
        else:
            return "invalid file type"
@app.route('/convert_to_csv', methods=['GET','POST'])
def convert_to_csv():
    if request.method == 'GET':
        return render_template('index.html')
    if request.method == 'POST':
        file = request.files['file']
        if file.content_type=='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet' or file.content_type=='application/vnd.ms-excel':
            df=pd.read_excel(file)
            response = Response(df.to_csv(),mimetype='text/csv',
                                headers={"Content-disposition": "attachment; filename=converted_file.csv"})
            return response
        else:
            return "invalid file type"
@app.template_filter('custom_filter')
def custom_filter(s):
    return ''.join(c.upper() if i%2==0 else c.lower() for i,c in enumerate(s))

if __name__ == '__main__':
    app.run(debug=True,host='0.0.0.0',port=5000)