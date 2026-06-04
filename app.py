"""
Todo API Application 📝
A simple and efficient REST API for managing tasks, 
allowing users to create, update, delete, and track their daily todos.
"""

from flask import Flask 

# ------------------ 
#  Create Flask app
# ------------------
app = Flask(__name__) 


# -------------
# ROUTE ⏩
# -------------
@app.route("/", methods=["GET"]) 
def home():    
    return {"message": "App Running Successfully 🚀 "}


# ----------------------------- create todo ----------------------------- 
@app.route("/todo/create", methods=["POST"]) 
def createTodo():    
    return {"message": "Todo created successfully ✅ "}

# ----------------------------- read todo ----------------------------- 
@app.route("/todos", methods=["GET"]) 
def readTodo():    
    return {"message": "Todo read successfully 👀 "}


# ----------------------------- update todo ----------------------------- 
@app.route("/todo/modify", methods=["PUT"]) 
def updateTodo():    
    return {"message": "Todo updated successfully ✏️ "}


# ----------------------------- delete todo ----------------------------- 
@app.route("/todo/remove", methods=["DELETE"]) 
def deleteTodo():    
    return {"message": "Todo deleted successfully 🗑️ "}


# -------------
# SERVER 🌍 
# -------------
if __name__ == "__main__": 
    app.run(debug=True)

