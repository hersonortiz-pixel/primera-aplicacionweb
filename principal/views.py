from django.http import HttpResponse

def inicio(request):
    return HttpResponse("Hola, esta es mi primera aplicación web con Django")