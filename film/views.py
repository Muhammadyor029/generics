from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, mixins, generics
from .models import Film
from .serializers import KinoSerializer


class FilmListCreateAPIView(APIView):
    def get(self, request):
        kinolar = Film.objects.all()
        serializer_class = KinoSerializer(kinolar, many=True)
        return Response(serializer_class.data, status=status.HTTP_200_OK)

    def post(self, request):
        serializer_class = KinoSerializer(data=request.data)
        if serializer_class.is_valid():
            serializer_class.save()
            return Response(serializer_class.data, status=status.HTTP_201_CREATED)
        return Response(serializer_class.errors, status=status.HTTP_400_BAD_REQUEST)


class KinoDetailMixinView(
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    generics.GenericAPIView
):

    queryset = Film.objects.all()
    serializer_class = KinoSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)



    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
class KinoGenericAPIView(generics.ListCreateAPIView):
    serializer_class = KinoSerializer
    def get_queryset(self):
        queryset = Film.objects.all()
        search = self.request.query_params.get("search")
        if search:
            queryset = queryset.filter(
                title__icontains=search
            ).order_by("price")
        return queryset
class KinoDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Film.objects.all()
    serializer_class = KinoSerializer