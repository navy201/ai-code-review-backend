from django.urls import path

from .views import (
    CodeSubmissionListCreateView,
    ReviewCodeView,
    ReviewHistoryView,
    DashboardView,
    ReviewPDFView,
    RegisterView,
    ReportsView,
    ProfileView,
)

urlpatterns = [
    path("register/", RegisterView.as_view(), name="register"),
    path("submissions/", CodeSubmissionListCreateView.as_view(), name="submissions"),
    path("review/", ReviewCodeView.as_view(), name="review"),
    path("history/", ReviewHistoryView.as_view(), name="history"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("review-pdf/<int:pk>/", ReviewPDFView.as_view(), name="review-pdf"),
    path("reports/", ReportsView.as_view(), name="reports"),
    path("profile/", ProfileView.as_view(), name="profile"),
]