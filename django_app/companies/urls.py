from django.urls import path
from .views import (
    CompanyListView,
    CompanyDetailView,
    CompanyFinancialsView,
    CompanyMlScoreView,
)

urlpatterns = [
    path('companies/', CompanyListView.as_view(), name='company-list'),
    path('companies/<str:company_id>/', CompanyDetailView.as_view(), name='company-detail'),
    path('companies/<str:company_id>/financials/', CompanyFinancialsView.as_view(), name='company-financials'),
    path('companies/<str:company_id>/ml-score/', CompanyMlScoreView.as_view(), name='company-ml-score'),
]