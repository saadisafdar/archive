from django.http import HttpResponse

def feedback_form(request):
    return HttpResponse("Please submit your feedback")

def feedback_submission(request, name, email, rating, comments):
    if not (1 <= rating <= 5):
        return HttpResponse("Error: rating must be between 1 and 5.", status=400)
    return HttpResponse(
        f"Thank you, {name} ({email}). Rating: {rating}/5. Comments: {comments}"
    )