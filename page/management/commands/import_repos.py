# management/commands/import_repos.py
import json
from django.core.management.base import BaseCommand
from django.db import transaction

from page.models import Repo

BATCH = 2000  # sinov uchun; memory va serverga qarab oshiring

class Command(BaseCommand):
    help = "Import repos from a JSON array file"

    def add_arguments(self, parser):
        parser.add_argument('path', type=str)

    def handle(self, *args, **options):
        path = options['path']
        objs = []
        count = 0
        with open(path, 'r', encoding='utf-8') as f:
            data = json.load(f)  # agar fayl juda katta bo'lsa, stream qiling (ijson)
            for item in data:
                total_lang_size = sum(l.get('size',0) for l in item.get('languages',[]))
                repo = Repo(
                    owner=item.get('owner'),
                    name=item.get('name'),
                    name_with_owner=item.get('nameWithOwner') or f"{item.get('owner')}/{item.get('name')}",
                    stars=item.get('stars') or 0,
                    forks=item.get('forks') or 0,
                    watchers=item.get('watchers') or 0,
                    is_fork=item.get('isFork') or False,
                    is_archived=item.get('isArchived') or False,
                    languages=item.get('languages') or [],
                    language_count=item.get('languageCount') or 0,
                    primary_language=item.get('primaryLanguage'),
                    disk_usage_kb=item.get('diskUsageKb') or 0,
                    pull_requests=item.get('pullRequests') or 0,
                    issues=item.get('issues') or 0,
                    total_language_size=total_lang_size
                )
                objs.append(repo)
                if len(objs) >= BATCH:
                    Repo.objects.bulk_create(objs, batch_size=500)
                    count += len(objs)
                    print(f"Inserted {count} repos")
                    objs = []
            if objs:
                Repo.objects.bulk_create(objs, batch_size=500)
                count += len(objs)
                print(f"Inserted total {count} repos")
        print("Done.")
