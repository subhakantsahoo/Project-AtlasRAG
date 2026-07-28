from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie
from app.core.config import settings

from app.models.user import User


class Database:

    client: AsyncIOMotorClient = None

    @classmethod
    async def connect_db(cls):

        cls.client = AsyncIOMotorClient(
            settings.MONGODB_URI
        )

        database = cls.client[ settings.DATABASE_NAME]

        await init_beanie(
            database=database,
            document_models=[
                User
            ]
        )

        print("MongoDB Connected Successfully")

    @classmethod
    async def close_db(cls):

        if cls.client:
            cls.client.close()

        print("MongoDB Connection Closed")