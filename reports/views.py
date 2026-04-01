from django.shortcuts import render
import random
from datetime import datetime

stored_reports = {}

def home(request):
    return render(request, 'home.html', {
        'reports': stored_reports  # ✅ FIX
    })


def report_issue(request):
    message = None
    reference = None
    error = None

    selected_type = request.GET.get('type')
    location = request.GET.get('location')

    if request.method == "POST":
        issue_type = request.POST.get('issue_type')
        description = request.POST.get('description')

        if not issue_type or not description:
            error = "Please fill in all fields"
        else:
            reference = str(random.randint(1000, 9999))

            stored_reports[reference] = {
                "type": issue_type,
                "status": random.choice(["Pending", "In Progress", "Resolved"]),
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "location": location
            }

            message = True

    return render(request, 'report_issue.html', {
        'message': message,
        'reference': reference,
        'error': error,
        'selected_type': selected_type,
        'location': location
    })


def track_issues(request):
    status = None
    error = None

    if request.method == "POST":
        ref = request.POST.get('reference')

        if not ref or not ref.isdigit():
            error = "Numbers only"
        elif ref in stored_reports:
            status = stored_reports[ref]["status"]
        else:
            status = "Not Found"

    return render(request, 'track_issues.html', {
        'status': status,
        'error': error,
        'reports': stored_reports  # ✅ FIX
    })