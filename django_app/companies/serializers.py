from rest_framework import serializers
from .models import (
    DimCompany, DimSector, FactProfitLoss,
    FactBalanceSheet, FactCashflow, FactMlScores, DimHealthLabel
)


class CompanyListSerializer(serializers.ModelSerializer):
    sector_name = serializers.CharField(source='sector.sector_name', default=None)
    class Meta:
        model = DimCompany
        fields = [
            'company_id', 'company_name', 'sector_name',
            'roce_percentage', 'roe_percentage',
            'face_value', 'book_value', 'website'
        ]


class CompanyDetailSerializer(serializers.ModelSerializer):
    sector_name = serializers.CharField(source='sector.sector_name', default=None)
    class Meta:
        model = DimCompany
        fields = '__all__'


class ProfitLossSerializer(serializers.ModelSerializer):
    year_label = serializers.CharField(source='year_str')
    class Meta:
        model = FactProfitLoss
        exclude = ['company', 'year']


class BalanceSheetSerializer(serializers.ModelSerializer):
    year_label = serializers.CharField(source='year_str')
    class Meta:
        model = FactBalanceSheet
        exclude = ['company', 'year']


class CashflowSerializer(serializers.ModelSerializer):
    year_label = serializers.CharField(source='year_str')
    class Meta:
        model = FactCashflow
        exclude = ['company', 'year']


class MlScoreSerializer(serializers.ModelSerializer):
    health_label = serializers.CharField(source='health_label.health_label', default=None)
    year_value = serializers.IntegerField(source='year.year_value', default=None)
    class Meta:
        model = FactMlScores
        fields = [
            'year_value', 'overall_score', 'growth_score',
            'profitability_score', 'risk_score', 'health_label'
        ]