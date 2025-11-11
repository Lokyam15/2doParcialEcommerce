from rest_framework import serializers
from .models import Opinion

class OpinionSer(serializers.ModelSerializer):
    class Meta:
        model = Opinion
        fields = "__all__"

    def validate_rating(self, v):
        if v < 1 or v > 5:
            raise serializers.ValidationError("rating debe estar entre 1 y 5")
        return v
