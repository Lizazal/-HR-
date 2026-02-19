from django.db import models
from django.contrib.auth.models import Permission, AbstractUser


class Role(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
    permissions = models.ManyToManyField(Permission, blank=True)

    def __str__(self):
        return self.name


class User(AbstractUser):
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True, related_name="users")

    def has_perm(self, perm, obj=None):
        if super().has_perm(perm, obj=obj):
            return True
        if not self.role:
            return False
        if "." in perm:
            app_label, codename = perm.split(".", 1)
            return self.role.permissions.filter(content_type__app_label=app_label, codename=codename).exists()
        return self.role.permissions.filter(codename=perm).exists()
