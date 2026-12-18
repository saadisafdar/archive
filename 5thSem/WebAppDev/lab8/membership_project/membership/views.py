from django.http import HttpResponse

def register(request):
    return HttpResponse("Please register yourself (UW-24-CS-BS-088)")

def registration_confirmation(request, name, email, age, password):
    if age < 18:
        return HttpResponse("Error: age must be 18 or older.", status=400)
    return HttpResponse(f"Registration confirmed for {name} ({email}), Age: {age}.")