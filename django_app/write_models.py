# -*- coding: utf-8 -*-
content = """\
from django.db import models


class DimSector(models.Model):
    sector_id = models.AutoField(primary_key=True)
    sector_name = models.CharField(unique=True, max_length=100, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'dim_sector'


class DimYear(models.Model):
    year_id = models.AutoField(primary_key=True)
    year_value = models.IntegerField(unique=True)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'dim_year'


class DimHealthLabel(models.Model):
    health_label_id = models.AutoField(primary_key=True)
    health_label = models.CharField(unique=True, max_length=50)
    class Meta:
        managed = False
        db_table = 'dim_health_label'


class DimCompany(models.Model):
    company_id = models.TextField(primary_key=True)
    company_logo = models.TextField(blank=True, null=True)
    company_name = models.TextField(blank=True, null=True)
    chart_link = models.TextField(blank=True, null=True)
    about_company = models.TextField(blank=True, null=True)
    website = models.TextField(blank=True, null=True)
    nse_profile = models.TextField(blank=True, null=True)
    bse_profile = models.TextField(blank=True, null=True)
    face_value = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    book_value = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    roce_percentage = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    roe_percentage = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    sector = models.ForeignKey(DimSector, models.DO_NOTHING, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'dim_company'


class FactProfitLoss(models.Model):
    company = models.ForeignKey(DimCompany, models.DO_NOTHING, primary_key=True)
    year_str = models.TextField(db_column='year', blank=True, null=True)
    year = models.ForeignKey(DimYear, models.DO_NOTHING, db_column='year_id', blank=True, null=True)
    sales = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    expenses = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    operating_profit = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    opm_percentage = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    other_income = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    interest = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    depreciation = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    profit_before_tax = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    tax_percentage = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    net_profit = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    eps = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    dividend_payout = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    net_profit_margin_pct = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    expense_ratio_pct = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'fact_profit_loss'
        unique_together = (('company', 'year'),)


class FactBalanceSheet(models.Model):
    company = models.ForeignKey(DimCompany, models.DO_NOTHING, primary_key=True)
    year_str = models.TextField(db_column='year', blank=True, null=True)
    year = models.ForeignKey(DimYear, models.DO_NOTHING, db_column='year_id', blank=True, null=True)
    equity_capital = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    reserves = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    borrowings = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    other_liabilities = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    total_liabilities = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    fixed_assets = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    cwip = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    investments = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    other_asset = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    total_assets = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    debt_to_equity = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'fact_balance_sheet'
        unique_together = (('company', 'year'),)


class FactCashflow(models.Model):
    company = models.ForeignKey(DimCompany, models.DO_NOTHING, primary_key=True)
    year_str = models.TextField(db_column='year', blank=True, null=True)
    year = models.ForeignKey(DimYear, models.DO_NOTHING, db_column='year_id', blank=True, null=True)
    operating_activity = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    investing_activity = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    financing_activity = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    net_cash_flow = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    free_cash_flow = models.DecimalField(max_digits=18, decimal_places=2, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'fact_cashflow'
        unique_together = (('company', 'year'),)


class FactMlScores(models.Model):
    score_id = models.AutoField(primary_key=True)
    company = models.ForeignKey(DimCompany, models.DO_NOTHING, blank=True, null=True)
    year = models.ForeignKey(DimYear, models.DO_NOTHING, blank=True, null=True)
    growth_score = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    profitability_score = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    risk_score = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    overall_score = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    health_label = models.ForeignKey(DimHealthLabel, models.DO_NOTHING, blank=True, null=True)
    class Meta:
        managed = False
        db_table = 'fact_ml_scores'
"""

with open('companies/models.py', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done')