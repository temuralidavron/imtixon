from django.core.cache import cache
from django.db.models import Sum, Max, Min, Count, Avg
from rest_framework.response import Response
from rest_framework.views import APIView

from page.models import Repo

MIN_SIZE = 1_000_000
class ReposStatsAPIView(APIView):
    def get(self, request):
        key = "repos_stats"
        data = cache.get(key)
        if not data:  # agar cache’da bo‘lmasa
            qs = Repo.objects.filter(total_language_size__gt=MIN_SIZE)
            data = qs.aggregate(
                count=Count('id'),
                stars_sum=Sum('stars'),
                stars_avg=Avg('stars'),
                stars_max=Max('stars'),
                stars_min=Min('stars'),
                forks_sum=Sum('forks'),
                watchers_sum=Sum('watchers'),
                disk_usage_kb_sum=Sum('disk_usage_kb'),
            )
            cache.set(key, data, timeout=60 * 60 * 24)  # 1 kun
        return Response(data)


class ReposByLanguageStatsAPIView(APIView):
    def get(self, request):
        key = "repos_by_language_stats"
        data = cache.get(key)
        if not data:
            qs = Repo.objects.filter(total_language_size__gt=MIN_SIZE)
            data = list(
                qs.values('primary_language').annotate(
                    count=Count('id'),
                    stars_sum=Sum('stars'),
                    stars_avg=Avg('stars'),
                    forks_sum=Sum('forks'),
                ).order_by('-stars_sum')
            )
            cache.set(key, data, timeout=60 * 60 * 24)  # 1 kun
        return Response(data)
