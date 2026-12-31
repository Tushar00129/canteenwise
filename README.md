# CanteenWise — Smart Food. Less Waste.

CanteenWise is a food analytics and decision-support application designed to help college canteens understand food demand, monitor leftovers, analyze sales, and make better food preparation decisions.

## Problem Statement

College canteens often face challenges in estimating daily food demand. Preparing too much food can lead to unnecessary waste, while preparing too little can affect availability and customer satisfaction.

CanteenWise aims to support better canteen planning through data analysis, demand estimation, and visual insights.

## Research and Fieldwork

Fieldwork was conducted to understand the existing food preparation and management practices at the college canteen.

The research focused on:
- Understanding how food demand is estimated.
- Identifying challenges in food preparation and planning.
- Observing leftover food and potential wastage.
- Understanding how sales and inventory information can support better decisions.

## Existing Solutions

### 1. FAO Optiwaste

FAO Optiwaste helps organizations track and analyze food waste through digital records and reporting.

Source: https://www.fao.org/platform-food-loss-waste/food-waste/fao-optiwaste

### 2. Amrita Campus Food Waste Tracking

Amrita describes campus-level measurement and monitoring of food waste.

Source: https://www.amrita.edu/unsdg-26/sdg2/campus-food-waste-tracking/

## Project Overview

CanteenWise provides an interactive dashboard that transforms food-related data into meaningful visual insights. It helps users analyze sales, understand demand patterns, monitor leftovers, and make informed preparation decisions.

## Key Features

- **Interactive Dashboard:** Displays important food and sales metrics.
- **Food Analytics:** Analyzes food performance and sales trends.
- **Demand Estimation:** Uses historical data and moving averages to estimate demand.
- **Preparation Recommendations:** Provides suggested preparation quantities with a safety buffer.
- **Leftover Monitoring:** Tracks leftover quantities and percentages.
- **Cost Analysis:** Provides estimated cost-related insights.
- **Data Visualization:** Uses interactive charts for easier analysis.
- **CSV Reports:** Supports downloading reports for further analysis.

## Project Screenshots

### Main Dashboard
![CanteenWise Main Dashboard](data/screenshots/maindashb.jpg)

### Food Analytics
![Food Analytics](data/screenshots/foodanalytics1.jpg)

### Food Analytics Details
![Food Analytics Details](data/screenshots/foodanalytics2.jpg)

### Demand Forecast
![Demand Forecast](data/screenshots/demand.jpg)

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| Plotly | Interactive data visualization |
| CSV | Data storage |

## Project Structure

```text
CanteenWise/
│
├── app.py
├── requirements.txt
├── README.md
│
└── data/
    └── screenshots/
        ├── maindashb.jpg
        ├── foodanalytics1.jpg
        ├── foodanalytics2.jpg
        └── demand.jpg