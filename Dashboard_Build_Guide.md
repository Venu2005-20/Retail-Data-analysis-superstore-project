# Superstore Power BI Dashboard – Starter Pack

## Dataset
`Superstore_Final_Cleaned.csv` contains 9,994 rows and 22 columns.

## Import
1. Open Power BI Desktop.
2. Home → Get data → Text/CSV.
3. Select `Superstore_Final_Cleaned.csv` from this folder.
4. Select **Transform Data** only if you want to inspect types; otherwise choose **Load**.
5. In Model view, confirm Order Date and Ship Date are Date; Sales and Profit are Decimal number; Quantity and Shipping Days are Whole number.
6. Rename the imported table to `Superstore` if Power BI gives it another name.

## Suggested one-page report layout
- Header: Superstore Sales & Profit Analysis
- KPI cards: Total Sales, Total Profit, Total Orders, Profit Margin %
- Trend: Sales and Profit by Order Date (month/year)
- Bar chart: Sales by Category and Sub-Category
- Bar chart: Profit by Region
- Donut: Sales by Segment
- Scatter: Discount vs Profit
- Table: Top 10 Products by Sales (Product Name, Sales, Profit)
- Slicers: Order Date, Region, Segment, Category, Ship Mode

## Add measures
Open `DAX_Measures.txt`. Create each measure via Modeling → New measure.
These measures expect the table name to be `Superstore`.

## Apply theme
View → Themes → Browse for themes → select `Superstore_Theme.json`.

## Important
This is a Power BI import-ready project pack, not a native `.pbix` report. A `.pbix` must be generated and saved by Power BI Desktop. The pack includes your cleaned source CSV, DAX measures, theme, and exact dashboard build plan so you can create and save the native PBIX on your computer.
