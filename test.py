from fastapi import FastAPI
app = FastAPI()


@app.get("/prashanto")
def add(a:int,b:int):
    return a+b

print(add(3,4))
