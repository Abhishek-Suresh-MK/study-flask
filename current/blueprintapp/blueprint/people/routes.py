from flask import Flask,render_template,redirect,url_for,Blueprint,request

from blueprintapp.app import db

from blueprintapp.blueprint.people.models import Person

people=Blueprint("people",__name__,template_folder="templates")

@people.route('/')
def index():
    people=Person.query.all()
    return render_template('people/index.html',people=people)


@people.route('/create',methods=['GET','POST'])
def create():
    if request.method=='GET':
        return render_template("people/create.html")
    elif request.method=="POST":
        name=request.form.get('name')
        age=int(request.form.get('age'))
        job=request.form.get('job')

        job=job if job !='' else None

        people=Person(name=name,age=age,job=job)

        db.session.add(people)
        db.session.commit()

        return redirect(url_for('people.index'))

