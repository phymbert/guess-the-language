import random
from datetime import timedelta

from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import AnswerForm, CandidateForm
from .models import Answer, Candidate, QuizSettings, Snippet


def _get_settings() -> QuizSettings:
    settings = QuizSettings.objects.first()
    if settings is None:
        settings = QuizSettings.objects.create(max_time_seconds=300)
    return settings


def _get_leaderboard(limit: int = 10):
    return Candidate.objects.filter(finished_at__isnull=False).order_by("-score", "finished_at")[:limit]


def home(request):
    return render(
        request,
        "game/home.html",
        {
            "leaderboard": _get_leaderboard(),
        },
    )


def register(request):
    if request.method == "POST":
        form = CandidateForm(request.POST)
        if form.is_valid():
            candidate = Candidate.objects.create(
                first_name=form.cleaned_data["first_name"],
                last_name=form.cleaned_data["last_name"],
                email=form.cleaned_data["email"],
                started_at=timezone.now(),
            )
            snippet_ids = list(Snippet.objects.values_list("id", flat=True))
            random.shuffle(snippet_ids)
            request.session["candidate_id"] = candidate.id
            request.session["snippet_ids"] = snippet_ids
            request.session["question_index"] = 0
            request.session["start_time"] = candidate.started_at.isoformat()
            return redirect("quiz")
    else:
        form = CandidateForm()
    return render(request, "game/register.html", {"form": form, "leaderboard": _get_leaderboard()})


def _finalize(candidate: Candidate, request) -> None:
    score = candidate.answers.filter(is_correct=True).count()
    candidate.score = score
    candidate.finished_at = timezone.now()
    candidate.save(update_fields=["score", "finished_at"])
    request.session.pop("question_index", None)


def quiz(request):
    candidate_id = request.session.get("candidate_id")
    if not candidate_id:
        return redirect("register")

    candidate = get_object_or_404(Candidate, pk=candidate_id)
    settings = _get_settings()
    start_time = candidate.started_at
    elapsed = timezone.now() - start_time
    remaining_seconds = max(settings.max_time_seconds - int(elapsed.total_seconds()), 0)

    if remaining_seconds <= 0:
        _finalize(candidate, request)
        return redirect("results")

    snippet_ids = request.session.get("snippet_ids", [])
    index = request.session.get("question_index", 0)

    if index >= len(snippet_ids):
        _finalize(candidate, request)
        return redirect("results")

    snippet = get_object_or_404(Snippet, pk=snippet_ids[index])
    options = [snippet.option_a, snippet.option_b, snippet.option_c]

    if request.method == "POST":
        form = AnswerForm(request.POST, options=options)
        if form.is_valid():
            selected = form.cleaned_data["selected_language"]
            Answer.objects.update_or_create(
                candidate=candidate,
                snippet=snippet,
                defaults={
                    "selected_language": selected,
                    "is_correct": selected == snippet.correct_language,
                },
            )
            request.session["question_index"] = index + 1
            return redirect("quiz")
    else:
        form = AnswerForm(options=options)

    return render(
        request,
        "game/quiz.html",
        {
            "snippet": snippet,
            "form": form,
            "question_number": index + 1,
            "total_questions": len(snippet_ids),
            "remaining_seconds": remaining_seconds,
            "candidate": candidate,
        },
    )


def results(request):
    candidate_id = request.session.get("candidate_id")
    candidate = get_object_or_404(Candidate, pk=candidate_id) if candidate_id else None
    leaderboard = _get_leaderboard(15)
    return render(
        request,
        "game/results.html",
        {
            "candidate": candidate,
            "leaderboard": leaderboard,
        },
    )
