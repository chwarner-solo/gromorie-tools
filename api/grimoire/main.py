from fastapi import FastAPI
from strawberry.fastapi import GraphQLRouter

from grimoire.graphql.schema import schema

app = FastAPI(title="Grimoire API")

graphql_app = GraphQLRouter(schema)
app.include_router(graphql_app, prefix="/graphql")

@app.get("/health")
async def health():
    return {"status": "ok"}