from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi

from .models import Producto
from .serializers import ProductoSerializer

search_param = openapi.Parameter(
    'search', openapi.IN_QUERY, description='Buscar por nombre o descripción', type=openapi.TYPE_STRING
)
categoria_param = openapi.Parameter(
    'categoria', openapi.IN_QUERY, description='Filtrar por categoría', type=openapi.TYPE_STRING
)
marca_param = openapi.Parameter(
    'marca', openapi.IN_QUERY, description='Filtrar por marca', type=openapi.TYPE_STRING
)
activo_param = openapi.Parameter(
    'activo', openapi.IN_QUERY, description='Filtrar por estado activo', type=openapi.TYPE_BOOLEAN
)


# Create your views here.
@swagger_auto_schema(
    method='get',
    manual_parameters=[search_param, categoria_param, marca_param, activo_param],
    responses={200: ProductoSerializer(many=True)}
)
@api_view(['GET'])
def producto_list(request):
    productos = Producto.objects.all()

    search = request.GET.get('search')
    categoria = request.GET.get('categoria')
    marca = request.GET.get('marca')
    activo = request.GET.get('activo')

    if search:
        productos = productos.filter(nombre__icontains=search) | productos.filter(descripcion__icontains=search)
    if categoria:
        productos = productos.filter(categoria__nombre__icontains=categoria)
    if marca:
        productos = productos.filter(marca__icontains=marca)
    if activo is not None:
        if activo.lower() in ['true', '1', 'yes']:
            productos = productos.filter(activo=True)
        elif activo.lower() in ['false', '0', 'no']:
            productos = productos.filter(activo=False)

    serializer = ProductoSerializer(productos, many=True)
    return Response(serializer.data)
    
@swagger_auto_schema(
    method='post',
    request_body=ProductoSerializer,
    responses={201: ProductoSerializer()}
)
@api_view(['POST'])
def producto_create(request):
    serializer = ProductoSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@swagger_auto_schema(
    method='put',
    request_body=ProductoSerializer,
    responses={200: ProductoSerializer()}
)
@api_view(['PUT'])
def producto_detail(request, pk):
    try:
        producto = Producto.objects.get(pk=pk)
    except Producto.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    serializer = ProductoSerializer(producto, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
@swagger_auto_schema(
    method='delete',
    responses={204: 'No Content'}
)
@api_view(['DELETE'])
def producto_delete(request, pk):
    try:
        producto = Producto.objects.get(pk=pk)
    except Producto.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)
    
    producto.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)