from rest_framework import serializers
from django.contrib.auth.models import Permission
from .models import User, Role


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=8)

    class Meta:
        model = User
        fields = ["username", "password"]

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data["username"],
            password=validated_data["password"],
        )
        role, created = Role.objects.get_or_create(
            name="candidate",
            defaults={"description": "Candidates can create and manage only their own resumes"}
        )
        if created:
            view_perm = Permission.objects.get(codename="view_resume")
            add_perm = Permission.objects.get(codename="add_resume")
            change_perm = Permission.objects.get(codename="change_resume")
            delete_perm = Permission.objects.get(codename="delete_resume")
            role.permissions.set([view_perm, add_perm, change_perm, delete_perm])
        user.role = role
        user.save()
        return user
