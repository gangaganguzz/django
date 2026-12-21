from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from django.core.mail import send_mail
from .forms import ProductForm
from .models import Product
from reportlab.pdfgen import canvas
from io import BytesIO


def add_product(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)

        if form.is_valid():
            product = form.save()
            return redirect('product_detail', pk=product.pk)

    else:
        form = ProductForm()

    return render(request, 'shop/add_product.html', {'form': form})


def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)

    return render(request, 'shop/product_detail.html', {
        'product': product
    })


def download_pdf(request, pk):
    product = get_object_or_404(Product, pk=pk)

    buffer = BytesIO()
    pdf = canvas.Canvas(buffer)

    pdf.drawString(100, 750, "Product Details")
    pdf.drawString(100, 710, f"Name: {product.name}")
    pdf.drawString(100, 680, f"Description: {product.description}")
    pdf.drawString(100, 650, f"Price: {product.price}")

    pdf.save()

    buffer.seek(0)

    response = HttpResponse(
        buffer.getvalue(),
        content_type='application/pdf'
    )

    response['Content-Disposition'] = (
        f'attachment; filename="product_{pk}.pdf"'
    )

    return response


def send_product_email(request, pk):
    product = get_object_or_404(Product, pk=pk)

    send_mail(
        subject=f'Product Information - {product.name}',
        message=f"""
Product Details

Name: {product.name}
Description: {product.description}
Price: {product.price}
""",
        from_email=None,
        recipient_list=['gangaganguzz0@gmail.com'],
        fail_silently=False,
    )

    return HttpResponse("Product details sent successfully!")