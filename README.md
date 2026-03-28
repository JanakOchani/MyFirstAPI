JSON is a way of storing information, it is a type of file. It is entirely consisting of key-value pairs and arrays which consist of objects
OF key-value pairs. 
An API is an information package that a company releases, and it allows two programs to communicate with each other.
It comes in a JSON format, which any computer in any programming language should be able to access.
The two most common commands regarding APIs are GETS and POSTS. 
A GET command is used to get information from the API (read, select, view, etc.)
A POST command is used to add new information to the API or change existing information through edit or delete commands. 
The way to build an API is easy. Many programmers use FastAPI (a package in Python) to do this, and it is a common tool in backend development.
Next, uvicorn - we need to import this so our API has a server to run.

- One must first import the FastAPI package. Then open the terminal in PyCharm. Create an empty array of, for example, items.
- Then, define a get function. You can do this by annotating (@app.get("/")).
- Next, define a post function, and include the route, which in this case would be "/items".
- You can run specific commands in the PyCharm terminal to use these methods.
  - GET: -X GET http://127.0.0.1:8000/items
  - POST: -X POST -H "Content-Type: application/json" 'http://localhost:8000/items?item=whateveryouwant'
- You can also set limits, and this is used for determining how much of the array you inputted you want back. It is a GET command
  - curl -X GET -H "Content-Type: application/json" 'http://localhost:8000/items?limit2'


   









