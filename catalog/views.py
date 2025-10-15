from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import render
from .models import Game

def game_list(request):
    q = request.GET.get("q", "")
    platform = request.GET.get("platform")
    sort = request.GET.get("sort", "-updated_at")  # e.g. price_asc, price_desc

    qs = Game.objects.all()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(vendor__icontains=q))
    if platform:
        qs = qs.filter(platforms__contains=[platform])  # exact tag present

    sort_map = {
        "price_asc": "selling_price",
        "price_desc": "-selling_price",
        "date_desc": "-updated_at",
        "date_asc": "updated_at",
    }
    qs = qs.order_by(sort_map.get(sort, "-updated_at"))

    paginator = Paginator(qs, 20)
    page = request.GET.get("page")
    page_obj = paginator.get_page(page)

    platforms = ["win", "linux", "mac", "ps5", "xbox"]
    return render(
        request,
        "catalog/game_list.html",
        {"page_obj": page_obj, "q": q, "platform": platform, "sort": sort, "platforms": platforms},
    )