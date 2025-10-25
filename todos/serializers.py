from rest_framework import serializers
from .models import Todo

class TodoSerializer(serializers.ModelSerializer):
    owner = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Todo
        fields = ['id', 'owner', 'title', 'description', 'completed', 'created_at']
        read_only_fields = ['id', 'owner', 'created_at']
