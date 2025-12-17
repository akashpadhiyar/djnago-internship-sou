from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def homepage(request):
    return render(request,'home.html')

def aboutpage(request):    
    return render(request,'about.html')


def contactpage(request):
    return render(request,'contact.html')

def contactprocesspage(request):
    a = request.POST['txt1']
    b = request.POST['txt2']
    c = int(a) + int(b)
    print(c)
    
    return render(request,'ans.html',{'mya':a,'myb':b,'myc':c})


