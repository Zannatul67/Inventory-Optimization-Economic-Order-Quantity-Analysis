# Project Report: Inventory Optimization & Economic Order Quantity Analysis

## 1. Introduction
Inventory management is an important operational decision because excess inventory ties up working capital while insufficient inventory can cause stockouts. This project applies the Economic Order Quantity (EOQ) model and supporting inventory analytics to identify practical replenishment quantities.

## 2. Problem Statement
Determine an efficient order quantity for each SKU while balancing ordering and holding costs. The analysis also identifies when inventory should be reordered and which products deserve greater management attention.

## 3. Methodology
### EOQ
EOQ balances annual ordering cost and annual holding cost.

### Reorder Point
The project estimates reorder point as expected demand during lead time plus safety stock.

Assumptions:
- 250 working days per year
- 7-day supplier lead time
- 2 days of safety stock
- Constant average demand
- Constant ordering and holding costs

### ABC Analysis
Products are ranked by annual consumption value:
Annual Consumption Value = Annual Demand × Unit Cost

Products are classified as:
- A: cumulative value up to 70%
- B: cumulative value from 70% to 90%
- C: remaining products

## 4. Key Outputs
The Python program calculates:
- EOQ
- Orders per year
- Days between orders
- Annual ordering cost
- Annual holding cost
- Total relevant inventory cost
- Daily demand
- Safety stock
- Reorder point
- Annual consumption value
- ABC class

## 5. Business Interpretation
A lower EOQ is not automatically better. EOQ is a cost-balancing quantity: ordering below it tends to increase ordering frequency, while ordering far above it increases average inventory and holding cost.

A products in the ABC analysis should receive stronger monitoring because they account for a large share of inventory consumption value. C products can generally be managed with simpler replenishment rules.

## 6. Limitations
The project uses synthetic data and simplified assumptions. Real-world inventory optimization should consider demand variability, supplier reliability, quantity discounts, stockout costs, minimum order quantities, seasonal demand, and service-level targets.

## 7. Future Enhancements
- Add demand forecasting using historical sales.
- Add probabilistic safety stock based on demand variability.
- Add supplier lead-time variability.
- Build an interactive Streamlit dashboard.
- Add inventory turnover and days of inventory metrics.
- Optimize multiple warehouses and suppliers.

## 8. Conclusion
The project demonstrates how Python can convert basic inventory data into actionable replenishment recommendations. EOQ provides a transparent baseline for order quantities, while reorder-point and ABC analyses add operational context for inventory control.
