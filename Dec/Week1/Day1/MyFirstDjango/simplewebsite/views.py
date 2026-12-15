from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
# Create your views here.
def home(request):
    # return HttpResponse("this is home page")

#    data={
#     "name":"this is home page"
#     "descs":"home page"
#    }
    # return JsonResponse(data)

   return render (request,"home.html")

def about(request):
   return render (request,"about.html")