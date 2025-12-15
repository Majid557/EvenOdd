
from django.shortcuts import render ,redirect
def evenOdd(request):
    x=''

    if request.method == "POST":
        
        if request.POST.get('num1') == "":
            return render(request,"evenodd.html",{'error':True})

        n1=eval(request.POST.get('num1'))

        if n1%2==0:

            x="Even number"

        else:
            x="Odd number"
            

    return render(request,"evenodd.html",{'x':x})
