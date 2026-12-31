from django.db.models import F
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Choice, Question


def index(request):
    questions = Question.objects.order_by("-pub_date")[:5]
    return render(request, "polls/index.html", {"questions": questions})


@require_POST
def vote(request, question_id):
    choice = get_object_or_404(
        Choice, pk=request.POST.get("choice"), question_id=question_id
    )
    choice.votes = F("votes") + 1
    choice.save()
    return redirect("polls:index")