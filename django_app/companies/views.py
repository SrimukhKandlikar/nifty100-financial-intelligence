from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import (
    DimCompany, FactProfitLoss, FactBalanceSheet,
    FactCashflow, FactMlScores
)
from .serializers import (
    CompanyListSerializer, CompanyDetailSerializer,
    ProfitLossSerializer, BalanceSheetSerializer,
    CashflowSerializer, MlScoreSerializer
)


class CompanyListView(APIView):
    def get(self, request):
        companies = DimCompany.objects.select_related('sector').all()
        sector = request.query_params.get('sector')
        if sector:
            companies = companies.filter(sector__sector_name__icontains=sector)
        serializer = CompanyListSerializer(companies, many=True)
        return Response({'count': companies.count(), 'results': serializer.data})


class CompanyDetailView(APIView):
    def get(self, request, company_id):
        company = get_object_or_404(
            DimCompany.objects.select_related('sector'),
            company_id=company_id.upper()
        )
        serializer = CompanyDetailSerializer(company)
        return Response(serializer.data)


class CompanyFinancialsView(APIView):
    def get(self, request, company_id):
        company_id = company_id.upper()
        company = get_object_or_404(DimCompany, company_id=company_id)
        limit = int(request.query_params.get('years', 10))
        pl = FactProfitLoss.objects.filter(company=company).order_by('-year_str')[:limit]
        bs = FactBalanceSheet.objects.filter(company=company).order_by('-year_str')[:limit]
        cf = FactCashflow.objects.filter(company=company).order_by('-year_str')[:limit]
        return Response({
            'company_id': company_id,
            'profit_loss': ProfitLossSerializer(pl, many=True).data,
            'balance_sheet': BalanceSheetSerializer(bs, many=True).data,
            'cashflow': CashflowSerializer(cf, many=True).data,
        })


class CompanyMlScoreView(APIView):
    def get(self, request, company_id):
        company_id = company_id.upper()
        company = get_object_or_404(DimCompany, company_id=company_id)
        scores = FactMlScores.objects.filter(
            company=company
        ).select_related('year', 'health_label').order_by('-year__year_value')
        if not scores.exists():
            return Response(
                {'detail': 'No ML scores found for this company.'},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = MlScoreSerializer(scores, many=True)
        return Response({'company_id': company_id, 'ml_scores': serializer.data})