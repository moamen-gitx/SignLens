CSCI 101: Introduction to Computer Science
Lecture 12: Introduction to Web Programming

Agenda
▪ Introduction: What Is Web Programming?
➢ Overview of HTTML
➢ Overview of CSS
▪ Why Python for Web Programming?
▪ Python in Full-Web Development Workflows
▪ Python Web Frameworks:
➢ Flask – Lightweight and Flexible Framework
➢ Django – The "Batteries-Included" Framework
➢ FastAPI – Modern and High-Performance Framework
▪ Getting Started: Your First Python Web App
▪ Real-World Applications Using Python in Web Dev

What Is Web Programming?
▪ Web programming: refers to the development of applications that run on the web which
accessible via browsers and hosted on servers.
▪ It typically involves:
➢ Frontend (Client-side): includes HTML, CSS, JavaScript — what users see and interact with through the
web browser.
➢ Backend (Server-side): Handles requests from users, interacts with databases, performs business logic,
and returns responses. Includes Python, PHP, Ruby, — runs on the server (server-side languages).
➢ Full-stack: Combining both frontend and backend development.
▪ While JavaScript dominates the frontend, Python mastering the backend and is
increasingly used across the full web development lifecycle.

HTML
▪ HTML, or Hyper Text Markup Language, is a standard set of tags used to tell the web
browser how the content of your web pages and applications are structured.
▪ It is interpreted by your web browser (Google Chrome, Firefox, etc.) in order to display
content on your screen.
▪ Let’s see example:
<!DOCTYPE html>
<html lang="en">
<head>
<title>Hello!</title>
</head>
<body> Hello, world! </body>
<html>

HTML
1. In the first line, a declaration (to the web browser) that we are writing the
<!DOCTYPE html>
<html lang="en">
document in the latest version of HTML: HTML5.
<head>
<title>Hello!</title>
2. The page consists of nested HTML elements (such as html and body), each with </head>
<body> Hello, world! </body>
an opening and closing tag marked with either <element> for an opening and <html>
</element> for a closing.
3. HTML elements can include attributes, which give the browser extra information about the element. For
example, when we include lang="en" in our initial tag, we are telling the browser that we are using English as
our primary language.
4. Inside the HTML element, we typically want to include both a head and a body tag. The head element will
include information about your page, and the body element will contain what is actually visible to users who
visit the site.
5. Within the head, we have included a title for our webpage, which you’ll notice is displayed in the tab at the
top of our web browser.
6. Finally, we’ve included the text “Hello, world!” in the body, which is the visible part of our page

HTML
▪ When we open up this file in our browser, we get:

HTML
▪ Document Object Model:

HTML
Common HTML Tags:
▪ <h1>, <h2>, ..., <h6> which refers to list of headers.
▪ <ol> which refers to organized list tag
▪ <ul> which refers to unorganized list tag
▪ <li> which refers to inner list tag
▪ <img> which refers to display image tag
▪ <a> which refers to defines a hyperlink tag
▪ <table> which refers to display a table tag
▪ <form> a tag used to pass the data submitted by the user to the server.
▪ ...

HTML Example
<!DOCTYPE html>
<html lang="en">
<head>
<title>HTML Elements</title>
</head>
<body>
<!-- We can create headings using h1 through h6 as tags. -->
<h1>A Large Heading</h1>
<h2>A Smaller Heading</h2>
<h6>The Smallest Heading</h6>
<!-- The strong and i tags give us bold and italics respectively. -->
A <strong>bold</strong> word and an <i>italicized</i> word!
<!-- We can link to another page (such as cs50's page) using a. -->
View the <a href="https://cs50.harvard.edu/">CS50 Website</a>!
<!-- We used ul for an unordered list and ol for an ordered one. both ordered and unordered lists contain li, or list items. -->
An unordered list:
<ul>
<li>foo</li>
<li>bar</li>
<li>baz</li>
</ul>
An ordered list:
<ol>
<li>foo</li>
<li>bar</li>
<li>baz</li>
</ol>

HTML
<img src="../../images/duck.jpeg" alt="Rubber Duck Picture">
<!-- We can also see above that for some elements that don't contain other ones, closing tags are not necessary. -->
<!-- Here, we use a br tag to add white space to the page. -->
<br/> <br/>
<!-- A few different tags are necessary to create a table. -->
<table>
<thead>
<th>Ocean</th>
<th>Average Depth</th>
<th>Maximum Depth</th>
</thead>
<tbody>
<tr>
<td>Pacific</td>
<td>4280 m</td>
<td>10911 m</td>
</tr>
<tr>
<td>Atlantic</td>
<td>3646 m</td>
<td>8486 m</td>
</tr>
</tbody>
</table>
</body>
<html>

HTML

CSS
▪ Cascading Style Sheets (CSS), which is used for describing the presentation of elements within
an HTML page.
▪ CSS properties change the style of an element, writing something like color: blue or text-align:
center
▪ In this example below, we make a slight change to our very first file to give it a colorful heading:

CSS

CSS

CSS
There are far too many CSS properties:
▪ color: the color of text
▪ text-align: where elements are placed on the page
▪ background-color: can be set to any color
▪ width: in pixels or percent of a page
▪ height: in pixels or percent of a page
▪ padding: how much space should be left inside an element
▪ margin: how much space should be left outside an element
▪ font-family: type of font for text on page
▪ font-size: in pixels
▪ border: size type (solid, dashed, etc) color

Why Python for Web Programming?
▪ Popularity: Python is one of the most popular languages for web development.
▪ Frameworks: Python has powerful web frameworks (e.g., Django, Flask, FastAPI).
▪ Readability: Python’s code is easy to read and maintain.
▪ Community support: Large ecosystem, many tutorials and libraries.
▪ Large Ecosystem: Python has a rich ecosystem of packages (via PyPI — Python Package
Index) that support:
▪ Database management (SQLAlchemy)
▪ Security (OAuth, JWT)
▪ Testing (pytest)
▪ API creation (Flask, Django, FastAPI)

Why Python for Web Programming?
➢ Frontend (Client-side): includes HTML, CSS, JavaScript, Angular JS, React — what users see and interact
with through the web browser.
➢ Backend (Server-side): Handles requests from users, interacts with databases, performs business logic,
and returns responses. Includes Python, PHP, Ruby, — runs on the server (server-side languages).
➢ Full-stack: Combining both frontend and backend development.
➢ Additional features of Python in web programming:
❑ Python can also generate frontend code (HTML, CSS, JS) using templating engines (e.g., Jinja2
templates in Flask/Django).
✓ Jinja2 is a Python templating engine to generate dynamic text and markup formats like HTML,
XML.
❑ Python Can be integrated with frontend frameworks (React, Angular, Vue) via APIs.

Python in Full-Web Development Workflows
▪ Client: Sends HTTP requests (via browser or app).
▪ Web server: Receives requests (e.g., using Flask or Django app).
▪ Application logic: Python code processes data, applies rules and instructions.
▪ Database: Stores and retrieves data (e.g., using SQLAlchemy or Django ORM).
▪ Response: Server sends back dynamic HTML or data (JSON/XML).

Python Web Frameworks
1) Flask – Lightweight and Flexible Framework
2) Django – The "Batteries-Included" Framework
3) FastAPI – Modern and High-Performance Framework

Flask Framework
▪ Flask is a back-end framework. It handles server-side logic, processes HTTP
| requests,        |            | and    | interacts |          | with       | databases.   |      |             |       |
| ---------------- | ---------- | ------ | --------- | -------- | ---------- | ------------ | ---- | ----------- | ----- |
| ▪ Flask          | Framework: |        |           |          |            |              |      |             |       |
| ▪ Lightweight    |            |        | and       | Flexible | Option     |              |      |             |       |
| ▪ Microframework |            |        |           | with     | minimal    | overhead     |      |             |       |
| ▪ Great          | for        | small  |           | apps,    | APIs,      | and learning |      |             |       |
| ▪ Support        |            | secure |           | cookies  |            |              |      |             |       |
| ▪ You            | choose     |        | your      | tools    | (database, |              | form | validation, | etc.) |

Flask Framework
How to install Flask:
1- Install the latest version of Python.
2- Creating Virtual Environment (venv) where, virtual environments are separate
collections of Python libraries, one for each project.
> mkdir myproject
> cd myproject
> python3 -m venv venv
3- Make the Environment Active: (before you begin working on your project, turn on the
environment)
> venvScriptsactivate
The name of the current active environment will be shown in your shell prompt.

Flask Framework
How to install Flask:
4- Install Flask.
➢ Firstly, we’ll have to install Flask, which means you’ll also have to install pip.
> install pip
> pip install Flask

Flask Framework
➢ Let’s make our first flask app now. Flask application may look like this:
| from | flask import | Flask  |
| ---- | ------------ | ------ |
app = Flask(__name__)
@app.route('/’)
def home():
| res | = "Hello, World! This is our first Flask app." |     |
| --- | ---------------------------------------------- | --- |
return res

Flask Framework
from flask import Flask
➢ This imports the Flask class from the flask library.
app = Flask(__name__)
➢ This creates an instance of the Flask application.
➢ __name__ tells Flask where to look for resources (like templates and static files).
➢ Pass the ‘__name__’ argument which is the name of the application’s module or package. Flask needs this
to know where to look for resources like templates and static files.
@app.route('/’)
def home():
res = "Hello, World! This is our first Flask app."
return res
➢ @app.route('/') is a decorator that tells Flask to execute the home() function whenever the root URL (/) is
accessed.
➢ def home(): is the function that will be called when someone visits the main page of your website.
➢ return "Hello from Flask!" sends this text as the HTTP response.

Flask Framework
Component Purpose
Main web app class (from Flask
Flask
library)
app = Flask(...) Create app instance
@app.route('/') Route decorator for URL mapping
home() View function handling the route
return ... Sends response to the browser

Flask Framework
➢ After running the previous code, your console will show the following output
➢ This will start a built-in server, which is used for testing but probably not suitable for
production usage.
➢ This means that our app is running on http://127.0.0.1:5000/. Here 127.0.0.1 is the
default IP address.

Flask Framework
➢ Example 2:
➢ Modern online apps employ meaningful URLs. To tie a function to a URL, use the route()
decorator.
from flask import Flask  ▪ app.route(‘/’) will route to the home
app = Flask(__name__)
|     | page      |     | URL, |       | trailing |      | slash      |     | ‘/’ | is  |
| --- | --------- | --- | ---- | ----- | -------- | ---- | ---------- | --- | --- | --- |
|     | generally |     |      | used  |          | as a | convention |     |     | for |
|     | the       |     | home | page. |          |      |            |     |     |     |
@app.route('/’)
def index():
| ▪   | app.route(‘/hello’) |     |     |     |     | will | route |     | to  | the |
| --- | ------------------- | --- | --- | --- | --- | ---- | ----- | --- | --- | --- |
return "This is Home Page"
|     | hello |      | page | URL. |     |     |        |     |      |     |
| --- | ----- | ---- | ---- | ---- | --- | --- | ------ | --- | ---- | --- |
| ▪   | In    | this | way, | we   |     | can | render | as  | many |     |
@app.route(‘/hello’)
|     | distinct |     | web | page |     | URLs | we  | want. |     |     |
| --- | -------- | --- | --- | ---- | --- | ---- | --- | ----- | --- | --- |
def hello():
return "This is Hello, World Page"

Static Routes vs Dynamic Routes in Flask
➢ Static Routes:
➢ For each route functionalities we have to explicitly define the same function for each URL route.
@app.route('/Elon’)
def great():
return "Welcome Elon. What would you like to order."
@app.route(‘/John’)
def great():
return "Welcome John. What would you like to order."
➢ This code will greet different users with the same message according to each one route.

Static Routes vs Dynamic Routes in Flask
➢ Dynamic Routes:
➢ Instead of defining the same function for each route, we can add variable sections to a URL by
annotating sections with. The variable name is then sent to the defined function as the
parameter.
@app.route('/’)
def great(name):
return f" welcome {name}. What would you like to order. "
➢ In the route captures a value from the URL and passes it to the function. So even if million of
users route this web page, we can handle all the routes by defining merely one function.

HTTP Using Through Flask
▪ When we are searching for any web pages, to access their server and client employs
several HTTP (Hyper Text Transfer Protocol) methods to communicate.
▪ HTTP is a protocol that allows clients and servers to share information.
▪ HTTP is a request-response protocol to communicate between a client and a server. A
client (browser) sends an HTTP request to the server, and the server answers.
▪ HTTP Methods
▪ GET
▪ POST
▪ PUT
▪ HEAD
▪ DELETE
▪ PATCH
▪ OPTIONS

HTTP Using Through Flask
| ▪ Use | GET | to fetch | information | from | a certain | website. |
| ----- | --- | -------- | ----------- | ---- | --------- | -------- |
▪ Use POST to send data to a server to update or create a resource.
|     | from | flask import | request  |     |     |     |
| --- | ---- | ------------ | -------- | --- | --- | --- |
@app.route(‘/login, methods=['GET', 'POST']’)
|     | def | login():          |            |     |     |     |
| --- | --- | ----------------- | ---------- | --- | --- | --- |
|     |     | if request.method | == 'POST': |     |     |     |
return do_the_login()
else:
return show_the_login_form()

Python Web Libraries
# Typical Python web project structure
# requirements.txt example
Flask==2.3.3 # Web framework
SQLAlchemy==2.0.23 # Database ORM
Jinja2==3.1.2 # Templating engine
Requests==2.31.0 # HTTP client
Pydantic==2.4.2 # Data validation

Real-World Applications Using Python in Web Dev
Many major websites and platforms use Python:
▪ Instagram: Built with Django.
▪ Spotify: Uses Python for backend services and data analysis.
▪ Dropbox: Originally built in Python.
▪ Reddit: One of the largest Python-based websites.
▪ NASA: Uses Python for web-based data tools.
Python is also dominant in DevOps, cloud services, and serverless
computing.