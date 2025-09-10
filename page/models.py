from django.db import models

class Repo(models.Model):
    owner = models.CharField(max_length=200, db_index=True)
    name = models.CharField(max_length=200)
    name_with_owner = models.CharField(max_length=420, db_index=True)
    stars = models.IntegerField(default=0, db_index=True)
    forks = models.IntegerField(default=0)
    watchers = models.IntegerField(default=0)
    is_fork = models.BooleanField(default=False)
    is_archived = models.BooleanField(default=False)
    languages = models.JSONField(default=list)   # list of {name, size}
    language_count = models.IntegerField(default=0)
    primary_language = models.CharField(max_length=100, null=True, blank=True, db_index=True)
    disk_usage_kb = models.BigIntegerField(default=0)
    pull_requests = models.IntegerField(default=0)
    issues = models.IntegerField(default=0)
    pushed_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(null=True, blank=True)
    total_language_size = models.BigIntegerField(default=0, db_index=True)

    class Meta:
        indexes = [
            models.Index(fields=['total_language_size']),
            models.Index(fields=['primary_language']),
            models.Index(fields=['stars']),
        ]

    def __str__(self):
        return self.name_with_owner
