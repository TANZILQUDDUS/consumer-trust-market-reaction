# Consumer Trust & Market Reaction in Financial Services

## Project Overview

This project analyzes how consumer trust and complaint behavior vary across major U.S. financial institutions and whether complaint trends relate to short-term stock market movement.

The project combines CFPB consumer complaint data, stock price data, sentiment analysis, and data visualization to explore how consumers respond to financial institutions over time.

## Business Question

How do consumer complaints and sentiment differ across major financial institutions, and do complaint trends show any relationship with stock market performance?

## Companies Analyzed

 JPMorgan Chase
 Bank of America
 Wells Fargo

## Tools Used

 Python
 pandas
 matplotlib
 yfinance
 VADER Sentiment Analysis
 SQL-style aggregation with pandas
 GitHub

## Data Sources

 CFPB Consumer Complaint Database
 Yahoo Finance stock data accessed through yfinance

## Project Workflow

1. Collected stock price data for JPMorgan Chase, Bank of America, and Wells Fargo.
2. Downloaded CFPB consumer complaint data for the same financial institutions.
3. Cleaned and combined over 600,000 consumer complaint records.
4. Created complaint trend summaries by bank, year, product, issue, and response timeliness.
5. Performed sentiment analysis on a balanced sample of complaint narratives.
6. Compared monthly complaint volume with monthly stock return trends.
7. Created visualizations to communicate complaint behavior, sentiment patterns, and market reaction.

## Key Findings

### Complaint Volume

JPMorgan Chase had the highest complaint volume in the dataset, followed by Wells Fargo and Bank of America.

### Complaint Growth

JPMorgan Chase showed a strong increase in complaint volume from 2021 to 2025. Bank of America also increased over time, while the Wells Fargo file used in this analysis only contained 2023 complaint records.

### Sentiment

The sentiment analysis used a balanced sample of 5,000 complaint narratives per bank. Bank of America and JPMorgan Chase had more negative average sentiment scores, while Wells Fargo had a sentiment score closer to neutral.

### Response Timeliness

All three banks had high timely response rates, but the number of untimely responses differed by institution.

### Market Reaction

The project compared monthly complaint volume with average daily stock returns. The results showed weak positive correlations for Bank of America and JPMorgan Chase, while Wells Fargo showed a stronger positive correlation in the available data. These results should be interpreted carefully because complaint data coverage differed by bank.

## Visualizations

The project includes charts for:

 Total complaints by bank
 Complaints by year
 Top complaint products
 Top complaint issues
 Timely response rate by bank
 Average sentiment by bank
 Sentiment distribution by bank
 Complaint volume vs. stock return
 Complaint and stock return trends over time

Charts are saved in:

```text
dashboard/charts