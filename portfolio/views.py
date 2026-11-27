import json
from functools import wraps
from itertools import groupby

from django.db.models import Max
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.views.decorators.http import require_POST

from .forms import ContactForm
from .models import SiteProfile, Skill, Project, Education, Certification


def home(request):
    is_staff = request.user.is_authenticated and request.user.is_staff
    preview = bool(is_staff and request.GET.get("preview"))
    profile = SiteProfile.load()
    all_skills = list(Skill.objects.all())
    skills = [(c, list(i)) for c, i in groupby(sorted(all_skills, key=lambda s: s.order), key=lambda s: s.category)]
    return render(request, "portfolio/index.html", {
        "p": profile,
        "editing": is_staff and not preview,
        "preview": preview,
        "skills": skills,
        "all_skills": all_skills,
        "projects": Project.objects.all(),
        "education": Education.objects.all(),
        "certs": Certification.objects.all(),
    })


@require_POST
def contact(request):
    form = ContactForm(request.POST)
    ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"
    if form.is_valid():
        form.save()
        return JsonResponse({"ok": True}) if ajax else redirect("/#contact")
    if ajax:
        return JsonResponse({"ok": False, "errors": form.errors}, status=400)
    return redirect("/#contact")


# ---------- live editor API (staff only) ----------
EDITABLE = {
    "profile": (SiteProfile, {"name", "email", "phone", "location", "linkedin", "github", "summary", "about", "roles"}),
    "skill": (Skill, {"category", "name"}),
    "project": (Project, {"title", "tagline", "bullets", "tech", "link"}),
    "education": (Education, {"degree", "institution", "period", "score"}),
    "cert": (Certification, {"title", "issuer", "year", "description"}),
}
NEW_ITEM = {
    "skill": {"name": "New skill"},
    "project": {"title": "New project", "tagline": "One-line summary",
                "bullets": "What you built.\nWhat it achieved.", "tech": "Tech 1, Tech 2"},
    "education": {"degree": "Degree", "institution": "Institution", "period": "Year", "score": "Score"},
    "cert": {"title": "Certification name", "issuer": "Issuer", "year": "2026", "description": "What you learned."},
}


def staff_api(view):
    @wraps(view)
    def wrapper(request, *a, **kw):
        if not (request.user.is_authenticated and request.user.is_staff):
            return JsonResponse({"ok": False, "error": "login required"}, status=403)
        try:
            request.data = json.loads(request.body or "{}")
        except ValueError:
            return JsonResponse({"ok": False, "error": "bad json"}, status=400)
        return view(request, *a, **kw)
    return require_POST(wrapper)


@staff_api
def api_save(request):
    saved = 0
    for ch in request.data.get("changes", []):
        model, field, value = ch.get("model"), ch.get("field"), str(ch.get("value", ""))
        if model == "category" and field == "category":        # rename a whole skill group
            Skill.objects.filter(category=ch.get("id")).update(category=value[:60].strip() or "Skills")
            saved += 1
            continue
        if model not in EDITABLE or field not in EDITABLE[model][1]:
            continue
        Model = EDITABLE[model][0]
        max_len = Model._meta.get_field(field).max_length
        if max_len:
            value = value[:max_len]
        saved += Model.objects.filter(pk=ch.get("id")).update(**{field: value})
    return JsonResponse({"ok": True, "saved": saved})


@staff_api
def api_add(request):
    model = request.data.get("model")
    if model not in NEW_ITEM:
        return JsonResponse({"ok": False}, status=400)
    Model = EDITABLE[model][0]
    data = dict(NEW_ITEM[model])
    if model == "skill":
        data["category"] = (request.data.get("category") or "New category")[:60]
    data["order"] = (Model.objects.aggregate(m=Max("order"))["m"] or 0) + 1
    obj = Model.objects.create(**data)
    return JsonResponse({"ok": True, "id": obj.pk})


@staff_api
def api_delete(request):
    model = request.data.get("model")
    if model not in NEW_ITEM:
        return JsonResponse({"ok": False}, status=400)
    EDITABLE[model][0].objects.filter(pk=request.data.get("id")).delete()
    return JsonResponse({"ok": True})
