from django.http import HttpResponse
from django.shortcuts import render
from celeryapp.tasks import send_email_task



# Create your views here.
def send_mail_to_all(request):
    send_email_task.delay()
    return HttpResponse("Sent Email successfully...check your mail please")
