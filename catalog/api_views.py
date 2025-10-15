from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from .models import Game
from .serializers import GameSerializer

@api_view(["GET"])
def games_list(request):
    q = request.GET.get("q", "")
    platform = request.GET.get("platform")
    sort = request.GET.get("sort", "-updated_at")

    qs = Game.objects.all()
    if q:
        qs = qs.filter(Q(title__icontains=q) | Q(vendor__icontains=q))
    if platform:
        qs = qs.filter(platforms__contains=[platform])

    sort_map = {
        "price_asc": "selling_price",
        "price_desc": "-selling_price",
        "date_desc": "-updated_at",
        "date_asc": "updated_at",
    }
    qs = qs.order_by(sort_map.get(sort, "-updated_at"))

    return Response(GameSerializer(qs[:200], many=True).data)

@api_view(["GET"])
def game_detail(request, pk: int):
    game = Game.objects.get(pk=pk)
    return Response(GameSerializer(game).data)