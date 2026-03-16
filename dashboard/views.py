from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.db.models import Count
from django.db.models.functions import TruncMonth
from applications.models import Application
import json


@login_required
def dashboard_home(request):
    applications = Application.objects.filter(user=request.user)

    total = applications.count()
    interviews = applications.filter(status="interview").count()
    offers = applications.filter(status="offer").count()
    rejected = applications.filter(status="rejected").count()

    monthly_data = (
        applications
        .annotate(month=TruncMonth("created_at"))
        .values("month")
        .annotate(count=Count("id"))
        .order_by("month")
    )

    chart_labels = []
    chart_data = []

    for item in monthly_data:
        if item["month"]:
            chart_labels.append(item["month"].strftime("%b %Y"))
            chart_data.append(item["count"])

    context = {
        "total": total,
        "interviews": interviews,
        "offers": offers,
        "rejected": rejected,
        "chart_labels": json.dumps(chart_labels),
        "chart_data": json.dumps(chart_data),
    }

    return render(request, "dashboard/dashboard.html", context)
