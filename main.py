from fastapi import FastAPI
import uvicorn
from db import metadata, engine, database
from movies import movies

metadata.create_all(engine)

app = FastAPI()

app.include_router(movies)

@app.on_event("startup")
async def startup():
    await database.connect()


@app.on_event("shutdown")
async def shutdown():
    await database.disconnect()


@app.get('/',tags=["main"])
async def main():
    return {'ping':'pong'}


if __name__ == "__main__":
    uvicorn.run(app,host="localhost", port=8000, reload=False)




