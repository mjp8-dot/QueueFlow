from app.services.mails.notification_service import NotificationService

class EmailHandler:

    def __init__(self):
        self.notification_service = NotificationService()

    async def send_staff_invitation_email(self, staff_email: str, invitation_link: str):

        subject = "You're Invited to Join QueueFlow as a Staff Member"

        recipients = [staff_email]

        template_body = {
            "invitation_link": invitation_link,
            "staff_email": staff_email
        }

        data = {
            "subject": subject,
            "recipients": recipients,
            "template_body": template_body
        }

        return await self.notification_service.send_email(
            data,
            template_name="staff_invitation_email.html"
        )