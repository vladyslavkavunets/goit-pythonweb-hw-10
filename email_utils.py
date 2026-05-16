from fastapi_mail import FastMail, MessageSchema, ConnectionConfig, MessageType
from pydantic import EmailStr
from config import settings
import auth

conf = ConnectionConfig(
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_PORT=settings.MAIL_PORT,
    MAIL_SERVER=settings.MAIL_SERVER,
    MAIL_FROM_NAME="Contacts API",
    MAIL_STARTTLS=False,
    MAIL_SSL_TLS=True,
    USE_CREDENTIALS=True,
    VALIDATE_CERTS=False,
)


async def send_email(email: EmailStr, host: str):
    token = auth.create_email_token({"sub": email})
    message = MessageSchema(
        subject="Підтвердження електронної пошти",
        recipients=[email],
        body=f"Вітаємо! Щоб підтвердити пошту, перейдіть за посиланням: {host}auth/verify/{token}",
        subtype=MessageType.plain,
    )
    fm = FastMail(conf)
    await fm.send_message(message)
