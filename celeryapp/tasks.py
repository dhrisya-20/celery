from celery import shared_task
from django.core.mail import send_mail
from celeryproj import settings

@shared_task(bind=True)
def send_email_task(self):
    mail_subject="Hi from celery"
    message="I have completed this task by celery!!"
    to_email='silpasabari2203@gmail.com'
    send_mail(
        subject=mail_subject,
        message=message,
        from_email=settings.EMAIL_HOST_USER,
        recipient_list=[to_email],
        fail_silently=False,
    )
    return "Email Sent Successfully"


