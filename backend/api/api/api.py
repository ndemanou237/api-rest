from api.models import Product
from rest_framework.response import Response
from django.shortcuts import render, get_object_or_404
from rest_framework.decorators import api_view
from rest_framework import status
from api.api.serializer import ProductSerializer1
from api.api.serializer import ProductSerializer2

# developpement d'une api rest avec le decorateur api_view
@api_view(['GET','POST','PUT','DELETE','PATCH'])
def product_api_view(request, pk=None, *args, **kwargs):
    if request.method == 'GET':
        if pk is not None:
            product = get_object_or_404(Product, pk=pk)
            context={'request': request}
            serializer = ProductSerializer1(product, context=context)
            return Response(serializer.data, status=status.HTTP_200_OK)
        products = Product.objects.all()
        context={'request': request}
        serializer = ProductSerializer1(products, many=True, context=context)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    if request.method == 'POST':
        data = request.data
        name = data.get('name')
        # if name in ['shadow','noir','rouge']:
        #     return Response({'message': 'Your are not allowed to use this name'}, status=status.HTTP_400_BAD_REQUEST)
        context = {'request':request}
        serializer = ProductSerializer1(data=request.data, context=context)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'PUT':
        if pk is None:
            return Response({'message': 'you must provide a pk'}, status=status.HTTP_400_BAD_REQUEST)
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer1(product, data=request.data)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'DELETE':
        if pk is None:
            return Response({'message': 'you must provide a pk'}, status=status.HTTP_400_BAD_REQUEST)
        product = get_object_or_404(Product, pk=pk)
        product.delete()
        
        return Response({'message':'product deleted successfully'}, status=status.HTTP_400_BAD_REQUEST)
    
    if request.method == 'PATCH':
        if pk is None:
            return Response({'message': 'you must provide a pk'}, status=status.HTTP_400_BAD_REQUEST)
        product = get_object_or_404(Product, pk=pk)
        serializer = ProductSerializer1(product, data=request.data, partial=True)
        if serializer.is_valid(raise_exception=True):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)