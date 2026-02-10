from django.shortcuts import render
from rest_framework import generics
from rest_framework import generics
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Name
from .serializers import NameSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import render
from django.shortcuts import get_object_or_404, redirect





class NameDetailView(generics.RetrieveDestroyAPIView):
    queryset = Name.objects.all()
    serializer_class = NameSerializer



class NameListCreateView(generics.ListCreateAPIView):
    queryset = Name.objects.all()
    serializer_class = NameSerializer

    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]

    filterset_fields = ['gender']      # фильтр М/Ж
    search_fields = ['name']           # поиск
    ordering_fields = ['likes', 'popularity']




def index(request):
    # Фильтр по GET параметру ?q=
    query = request.GET.get('q', '')
    if query:
        names = Name.objects.filter(name__icontains=query)
    else:
        names = Name.objects.all()

    # ТОП-10 по лайкам
    top_names = Name.objects.order_by('-likes')[:10]

    return render(request, 'names/index.html', {
        'names': names,
        'top_names': top_names,
        'query': query
    })


# views.py
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Name


@api_view(['GET'])
def names_list(request):
    search = request.GET.get('search', '')
    if search:
        names = Name.objects.filter(name__icontains=search)
    else:
        names = Name.objects.all()

    data = [{"id": n.id, "name": n.name, "meaning": n.meaning, "likes": n.likes} for n in names]
    return Response(data)


@api_view(['GET'])
def top_10_names(request):
    top_names = Name.objects.order_by('-likes')[:10]
    data = [{"id": n.id, "name": n.name, "meaning": n.meaning, "likes": n.likes} for n in top_names]
    return Response(data)


@api_view(['POST'])
def like_name(request, pk):
    name = Name.objects.get(pk=pk)
    name.likes += 1
    name.save()
    # После лайка возвращаем обновлённый ТОП-10
    top_names = Name.objects.order_by('-likes')[:10]
    top_data = [{"id": n.id, "name": n.name, "likes": n.likes} for n in top_names]
    return Response({"success": True, "likes": name.likes, "top10": top_data})

