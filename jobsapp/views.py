from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def hyd_jobs_info(request):
    s = '<h1>Hyderabad Jobs Information</h1>'
    return HttpResponse(s)

def bang_jobs_info(request):
    s = '<h1>Bangalore Jobs Information</h1>'
    return HttpResponse(s)

def pune_jobs_info(request):
    s = '<h1>Pune Jobs Information</h1>'
    return HttpResponse(s)

def bbs_jobs_info(request):
    s = '<h1>Bhubaneswar Jobs Information</h1>'
    return HttpResponse(s)