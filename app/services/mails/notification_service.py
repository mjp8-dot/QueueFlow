
from fastapi_mail import FastMail, MessageSchema, MessageType
from app.config.mail_config import conf


class NotificationService:

    def __init__(self):
        self.fm = FastMail(conf)

    async def send_email(
        self,
        data: dict,
        template_name: str
    ):

        results = {
            "sent": [],
            "failed": []
        }

        for recipient in data["recipients"]:

            try:
                message = MessageSchema(
                    subject=data["subject"],
                    recipients=[recipient],
                    template_body=data["template_body"],
                    subtype=MessageType.html
                )

                await self.fm.send_message(
                    message,
                    template_name=template_name
                )

                results["sent"].append(recipient)

            except Exception as e:
                results["failed"].append({
                    "recipient": recipient,
                    "error": str(e)
                })

        return results
