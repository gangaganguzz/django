
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import render, redirect, get_object_or_404

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.status import (
    HTTP_200_OK,
    HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND
)

from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token

from .models import Product
from .forms import ProductForm
from .serializers import ProductSerializer


# -------------------------
# API VIEWS
# -------------------------

# SIMPLE API

@api_view(["GET"])
@permission_classes([AllowAny])
def simpleapi(request):
    return Response(
        {'text': 'Hello world, This is your first api call'},
        status=HTTP_200_OK
    )


# SIGNUP API

@api_view(['POST'])
@permission_classes([AllowAny])
def signup(request):
    form = UserCreationForm(data=request.data)

    if form.is_valid():
        form.save()
        return Response(
            "account created successfully",
            status=status.HTTP_201_CREATED
        )

    return Response(
        form.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# LOGIN API

@api_view(["POST"])
@permission_classes([AllowAny])
def login(request):
    username = request.data.get("username")
    password = request.data.get("password")

    if username is None or password is None:
        return Response(
            {'error': 'Please provide both username and password'},
            status=HTTP_400_BAD_REQUEST
        )

    user = authenticate(username=username, password=password)

    if not user:
        return Response(
            {'error': 'Invalid Credentials'},
            status=HTTP_404_NOT_FOUND
        )

    token, _ = Token.objects.get_or_create(user=user)

    return Response(
        {'token': token.key},
        status=HTTP_200_OK
    )


# CREATE PRODUCT API

@api_view(['POST'])
@permission_classes([AllowAny])
def product_create_api(request):

    serializer = ProductSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )


# -------------------------
# NORMAL CRUD VIEWS
# -------------------------

# CREATE PRODUCT

def product_create(request):

    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('retrieveproduct')

    else:
        form = ProductForm()

    return render(
        request,
        'productsapi/create.html',
        {'form': form}
    )


# READ PRODUCTS

def product_read(request):

    product_list = Product.objects.all()

    return render(
        request,
        'productsapi/retrieve.html',
        {'product_list': product_list}
    )


# UPDATE PRODUCT

def product_update(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)

        if form.is_valid():
            form.save()
            return redirect('retrieveproduct')

    else:
        form = ProductForm(instance=product)

    return render(
        request,
        'productsapi/update.html',
        {'form': form}
    )


# DELETE PRODUCT

def product_delete(request, id):

    product = get_object_or_404(Product, id=id)

    if request.method == 'POST':
        product.delete()
        return redirect('retrieveproduct')

    return render(
        request,
        'productsapi/delete.html',
        {'product': product}
    )


# HOME PAGE

def home(request):
    return render(request, 'base.html')

# READ PRODUCT API

@api_view(['GET'])
@permission_classes([AllowAny])
def product_read_api(request):

    products = Product.objects.all()

    serializer = ProductSerializer(products, many=True)

    return Response(
        serializer.data,
        status=status.HTTP_200_OK
    )

    # UPDATE PRODUCT API

@api_view(['PUT'])
@permission_classes([AllowAny])
def product_update_api(request, id):

    product = get_object_or_404(Product, id=id)

    serializer = ProductSerializer(product, data=request.data)

    if serializer.is_valid():
        serializer.save()

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    return Response(
        serializer.errors,
        status=status.HTTP_400_BAD_REQUEST
    )

    # DELETE PRODUCT API

@api_view(['DELETE'])
@permission_classes([AllowAny])
def product_delete_api(request, id):

    product = get_object_or_404(Product, id=id)

    product.delete()

    return Response(
        {'message': 'Product deleted successfully'},
        status=status.HTTP_200_OK
    )