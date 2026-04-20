from rest_framework import serializers
from .models import Dataset, DataElement

class DataElementSerializer(serializers.ModelSerializer):

    def validate_name(self, value):
        if " " in value:
            raise serializers.ValidationError("Field name should not contain spaces")
        return value
    class Meta:
        model = DataElement
        fields = '__all__'


class DatasetSerializer(serializers.ModelSerializer):
    elements = DataElementSerializer(many=True, read_only=True)

    class Meta:
        model = Dataset
        fields = ['id', 'name', 'description', 'elements']