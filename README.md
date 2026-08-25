# Inventory Optimization & Economic Order Quantity (EOQ) Analysis

## Project Overview
This Python project analyzes inventory data and calculates the Economic Order Quantity (EOQ) for each product. It also estimates ordering frequency, annual ordering/holding costs, reorder points, and ABC inventory classifications.

## Business Problem
A company needs to decide how much stock to order and when to reorder. Ordering too frequently increases ordering cost, while ordering too much increases inventory holding cost. The project uses EOQ and inventory analytics to recommend an efficient replenishment quantity.

## Objectives
- Calculate EOQ for every SKU.
- Estimate annual ordering and holding costs.
- Calculate total relevant inventory cost.
- Estimate orders per year and cycle length.
- Calculate safety stock and reorder point using demand and lead-time assumptions.
- Perform ABC classification using annual consumption value.
- Produce charts and an Excel report.

## Dataset
`data/inventory_data.csv` contains 20 example SKUs. Values are synthetic and are intended for educational/project use.

## EOQ Formula
EOQ = sqrt((2 × D × S) / H)

Where:
- D = annual demand
- S = ordering cost per order
- H = annual holding cost per unit
- H = unit cost × holding rate

## How to Run
1. Install Python 3.9+.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run:
   `python src/inventory_optimization.py`
4. Open the generated files in `reports/`.

## Output
The script generates:
- `reports/eoq_analysis.csv`
- `reports/inventory_optimization_report.xlsx`
- `reports/eoq_cost_comparison.png`
- `reports/abc_analysis.png`
- `reports/reorder_point.png`

## Project Structure
```
Inventory_Optimization_EOQ_Project/
├── data/
│   └── inventory_data.csv
├── src/
│   └── inventory_optimization.py
├── reports/
├── requirements.txt
├── README.md
├── PROJECT_REPORT.md
└── .gitignore
```
