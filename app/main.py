from fastapi import FastAPI

from app.api.router import router

app = FastAPI(

    title="Enterprise Intelligence Agent",

    version="1.0.0",

)

app.include_router(router)