from django.shortcuts import render
from django.http import HttpResponse
from django.core.mail import EmailMessage

from .forms import CertificateForm

from reportlab.pdfgen import canvas
from io import BytesIO


def certificate_form(request):

    if request.method == 'POST':

        form = CertificateForm(request.POST)

        if form.is_valid():

            # Get form data
            student_name = form.cleaned_data['student_name']
            student_email = form.cleaned_data['student_email']
            course_name = form.cleaned_data['course_name']
            completion_date = form.cleaned_data['completion_date']

            # Create PDF
            buffer = BytesIO()

            pdf = canvas.Canvas(buffer)

            pdf.setFont("Helvetica-Bold", 25)
            pdf.drawCentredString(
                300, 750,
                "CERTIFICATE OF COMPLETION"
            )

            pdf.setFont("Helvetica", 16)
            pdf.drawCentredString(
                300, 680,
                "This certificate is proudly presented to"
            )

            pdf.setFont("Helvetica-Bold", 22)
            pdf.drawCentredString(
                300, 620,
                student_name
            )

            pdf.setFont("Helvetica", 16)
            pdf.drawCentredString(
                300, 560,
                "For successfully completing"
            )

            pdf.setFont("Helvetica-Bold", 20)
            pdf.drawCentredString(
                300, 510,
                course_name
            )

            pdf.setFont("Helvetica", 14)
            pdf.drawCentredString(
                300, 440,
                f"Completion Date: {completion_date}"
            )

            pdf.save()

            buffer.seek(0)

            # Send Email with PDF Attachment
            email = EmailMessage(
                subject='Course Completion Certificate',

                body=f"""
Dear {student_name},

Congratulations!

You have successfully completed the course: {course_name}.

Completion Date: {completion_date}

Your certificate is attached.

Thank you.
""",

                from_email=None,

                to=[student_email]
            )

            email.attach(
                'certificate.pdf',
                buffer.getvalue(),
                'application/pdf'
            )

            email.send()

            # Download PDF
            response = HttpResponse(
                buffer.getvalue(),
                content_type='application/pdf'
            )

            response['Content-Disposition'] = (
                'attachment; filename="certificate.pdf"'
            )

            return response

    else:
        form = CertificateForm()

    return render(
        request,
        'training/certificate_form.html',
        {'form': form}
    )
