from app.schemas.user import UserCreate,UserUpdate,UserResponse,UserDelete
from app.models.user import User


class UserService:

    @staticmethod
    async def create_user(user: UserCreate):

        # Business logic

        db_user = User(**user.model_dump())

        await db_user.insert()

        return db_user


    @staticmethod
    async def update_user(user: UserUpdate):

        # Business Logic

        db_user - User(**user.model_dump())

        await db_user.update_user()

        return db_user

    @staticmethod
    async def get_user():

        # Business Logic

        return await User.find_all().to_list()

    @staticmethod
    async def delete_user(user: UserDelete ):

        # Business Logic

        db_user - User(**user.model_dump())

        await db_user.delete_user()

        return db_user
    