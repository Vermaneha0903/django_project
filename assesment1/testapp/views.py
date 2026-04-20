from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter

from .models import Dataset, DataElement
from .serializers import DatasetSerializer, DataElementSerializer


class DatasetViewSet(viewsets.ModelViewSet):
    queryset = Dataset.objects.all()
    serializer_class = DatasetSerializer

    def list(self, request, *args, **kwargs):
        include_elements = request.query_params.get('include_elements')

        queryset = self.get_queryset()
        serializer = self.get_serializer(queryset, many=True)

        data = serializer.data

        # ✅ elements remove logic
        if include_elements == 'false':
            for item in data:
                item.pop('elements', None)

        return Response(data)

    # GET /api/datasets/1/elements/?is_pii=true&data_type=string
    @action(detail=True, methods=['get'])
    def elements(self, request, pk=None):
        dataset = self.get_object()
        elements = dataset.elements.all()

        # FILTERING LOGIC
        is_pii = request.query_params.get('is_pii')
        data_type = request.query_params.get('data_type')
        name = request.query_params.get('name')

        if is_pii is not None:
            elements = elements.filter(is_pii=is_pii.lower() == 'true')

        if data_type:
            elements = elements.filter(data_type=data_type)
        
        if name:
            elements = self.elements.filter(name__icontains=name)

        serializer = DataElementSerializer(elements, many=True)
        return Response(serializer.data)

    #  POST /api/datasets/1/add_element/
    @action(detail=True, methods=['get','post'], serializer_class=DataElementSerializer)
    def add_element(self, request, pk=None):
        dataset = self.get_object()

        if request.method == 'GET':
            return Response({"message":"Use POST to add element"})
        
        data = request.data.copy()
        data['dataset'] = dataset.id

        serializer = self.get_serializer(data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(serializer.data)


class DataElementViewSet(viewsets.ModelViewSet):
    queryset = DataElement.objects.all()
    serializer_class = DataElementSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['data_type', 'is_pii']
    search_fields = ['name']

