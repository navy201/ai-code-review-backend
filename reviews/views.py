from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import CodeSubmission, AIReview
from .serializers import CodeSubmissionSerializer, AIReviewSerializer
from .ai_service import review_code

import json
from django.db.models import Avg

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
from django.http import HttpResponse
from io import BytesIO
from .models import AIReview

from django.contrib.auth.models import User
from .serializers import RegisterSerializer

from rest_framework.permissions import IsAuthenticated

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

class CodeSubmissionListCreateView(generics.ListCreateAPIView):
    serializer_class = CodeSubmissionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return CodeSubmission.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ReviewCodeView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        code = request.data.get("code", "")

        if not code.strip():
            return Response({"error": "No code provided"}, status=400)

        try:
            review = review_code(code)

            review = review.replace("```json", "")
            review = review.replace("```", "").strip()

            review_data = json.loads(review)

            submission = CodeSubmission.objects.create(
                user=request.user,
                title="Code Review",
                language="python",
                source_code=code
            )

            ai_review  = AIReview.objects.create(
                submission=submission,
                bugs=review_data.get("bugs", ""),
                security=review_data.get("security", ""),
                performance=review_data.get("performance", ""),
                readability=review_data.get("readability", ""),
                best_practices=review_data.get("best_practices", ""),
                improved_code=review_data.get("improved_code", ""),
                overall_score=review_data.get("overall_score", 0)
            )

            return Response({
                "review": review_data,
                "review_id": ai_review.id,
            })

        except Exception as e:
            return Response({
                "error": str(e)
            }, status=500)


class ReviewHistoryView(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    queryset = AIReview.objects.all().order_by("-id")
    serializer_class = AIReviewSerializer

class DashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):

        total_reviews = AIReview.objects.count()

        average_score = AIReview.objects.aggregate(
            Avg("overall_score")
        )["overall_score__avg"] or 0

        highest_score = AIReview.objects.order_by("-overall_score").first()

        lowest_score = AIReview.objects.order_by("overall_score").first()

        return Response({
            "total_reviews": total_reviews,
            "average_score": round(average_score, 2),
            "highest_score": highest_score.overall_score if highest_score else 0,
            "lowest_score": lowest_score.overall_score if lowest_score else 0,
        })
    


class ReviewPDFView(APIView):

    def get(self, request, pk):

        try:
            review = AIReview.objects.get(pk=pk)

            buffer = BytesIO()

            doc = SimpleDocTemplate(buffer)

            styles = getSampleStyleSheet()

            story = []

            story.append(Paragraph("<b>AI Code Review Report</b>", styles["Title"]))

            story.append(Paragraph(f"<b>Overall Score:</b> {review.overall_score}", styles["BodyText"]))

            story.append(Paragraph(f"<b>Bugs:</b> {review.bugs}", styles["BodyText"]))

            story.append(Paragraph(f"<b>Security:</b> {review.security}", styles["BodyText"]))

            story.append(Paragraph(f"<b>Performance:</b> {review.performance}", styles["BodyText"]))

            story.append(Paragraph(f"<b>Readability:</b> {review.readability}", styles["BodyText"]))

            story.append(Paragraph(f"<b>Best Practices:</b> {review.best_practices}", styles["BodyText"]))

            story.append(Paragraph("<b>Improved Code:</b>", styles["Heading2"]))

            story.append(Paragraph(review.improved_code.replace("\n", "<br/>"), styles["Code"]))

            doc.build(story)

            pdf = buffer.getvalue()

            buffer.close()

            response = HttpResponse(pdf, content_type="application/pdf")

            response["Content-Disposition"] = 'attachment; filename="AI_Review.pdf"'

            return response

        except AIReview.DoesNotExist:
            return Response({"error": "Review not found"}, status=404)
        
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer



class ReportsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        print(request.user)
        reports = AIReview.objects.filter(
            submission__user=request.user
        ).order_by("-created_at")

        data = []

        for report in reports:
            data.append({
                "id": report.id,
                "title": report.submission.title,
                "score": report.overall_score,
                "language": report.submission.language,
                "created_at": report.created_at,
            })

        return Response(data)
    

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user

        return Response({
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "email": user.email,
        })

    def put(self, request):
        user = request.user

        user.first_name = request.data.get("first_name", user.first_name)
        user.last_name = request.data.get("last_name", user.last_name)
        user.email = request.data.get("email", user.email)
        user.username = request.data.get("username", user.username)

        user.save()

        return Response({"message": "Profile updated successfully"})