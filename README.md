# 🌙 Zippto Night Owl Analytics

### Are Late-Night Food Delivery Orders Making or Losing Money?

**Business Analytics Project | 2026**

[![GitHub Repository](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/soniyashaik29/Zippto-Night-Owl-Analytics)
[![Live Dashboard](https://img.shields.io/badge/Streamlit-Live%20Dashboard-FF4B4B?logo=streamlit)](https://zippto-night-owl-analytics-5cotazjmhxd59kihqjn9y7.streamlit.app/)

---

## 🚀 Project Overview

Zippto is a food delivery business operating across multiple Indian cities. While late-night delivery provides additional convenience to customers, it also introduces higher operational costs, including rider expenses, packaging costs, and fixed store operating costs.

This project evaluates whether Zippto's late-night operations are financially sustainable.

Using Python, statistical analysis, and an interactive Streamlit dashboard, the project analyzes order performance, revenue, contribution margins, customer behavior, city-level profitability, and a free-delivery experiment.

**Business Question:**

Are late-night orders generating enough contribution to cover their operational costs, or are they creating losses for the business?

---

## 🔗 Project Links

| Resource | Link |
|---|---|
| Live Interactive Dashboard | [Open Dashboard](https://zippto-night-owl-analytics-5cotazjmhxd59kihqjn9y7.streamlit.app/) |
| GitHub Repository | [View Source Code](https://github.com/soniyashaik29/Zippto-Night-Owl-Analytics) |

---

## 🛠️ Technologies Used

- **Python** – Data cleaning, transformation, and analysis
- **Pandas & NumPy** – Data manipulation and numerical calculations
- **Matplotlib / Plotly** – Data visualization
- **Streamlit** – Interactive business dashboard
- **SciPy** – Statistical hypothesis testing
- **Jupyter Notebook** – Exploratory data analysis
- **Git & GitHub** – Version control and project management

---

## 📊 Key Business Findings

The analysis covers 16 weeks of operational data, with profitability evaluated from the launch date through November 23, 2026.

### 1. Overall Business Performance

| Metric | Result |
|---|---:|
| Cleaned Orders | 336,547 |
| Delivered Orders Analyzed Since Launch | 173,726 |
| Night Orders | 29,343 |
| Night Order Share | 16.89% |
| Night Average Order Value | ₹475.08 |
| Day Average Order Value | ₹575.30 |
| Night Contribution per Order | -₹22.78 |
| Day Contribution per Order | +₹97.17 |

### 2. Day vs Night Profitability

| Metric | Day | Night |
|---|---:|---:|
| Orders | 144,383 | 29,343 |
| Net Revenue | ₹2,00,67,264.76 | ₹33,36,581.57 |
| Contribution Before Night Store Fixed Costs | ₹1,40,30,313.76 | ₹14,29,286.57 |
| Night Store Fixed Costs | — | ₹20,97,600 |
| Final Contribution | ₹1,40,30,313.76 | -₹6,68,313.43 |
| Contribution per Order | +₹97.17 | -₹22.78 |

**Key Insight:** Late-night operations generated approximately ₹6.68 lakh in losses after accounting for night store fixed costs.

Although night orders contribute to business volume, the current operating model is not financially sustainable.

### 3. City-Level Night Profitability

| City | Night Orders | Final Contribution |
|---|---:|---:|
| Bengaluru | 10,070 | -₹27,015.72 |
| Mumbai | 8,973 | -₹93,621.58 |
| Gurugram | 5,239 | -₹2,74,579.95 |
| Hyderabad | 5,061 | -₹2,73,096.17 |

**Key Insight:**
- Bengaluru is closest to break-even.
- Gurugram records the largest total night contribution loss.
- Hyderabad records the lowest contribution per night order.

City-level differences suggest that a single operating strategy may not work equally well across all markets.

### 4. Customer Behavior

| Metric | Result |
|---|---:|
| Night Customers | 8,968 |
| Repeat Night Customers | 7,687 |
| Night Repeat Customer Rate | 85.72% |
| Night Average Order Value | ₹475.08 |
| Day Average Order Value | ₹575.30 |

**Key Insight:** Night customers demonstrate strong repeat behavior, indicating meaningful customer demand despite weak unit economics.

### 5. Free Delivery Experiment

The project evaluates a free-delivery experiment involving 42,000 assigned customers.

| Experiment Group | Assigned Customers | Night Orders |
|---|---:|---:|
| Control | 20,902 | 13,589 |
| Free Delivery | 21,098 | 15,754 |

**Experiment Results:**

- Night order rate increased by approximately **14.86%**.
- Welch's t-test statistic: **6.3914**
- P-value: **1.66 × 10⁻¹⁰**
- Result: Statistically significant increase in night order frequency.

**Business Interpretation:**

Free delivery appears to increase late-night order frequency. However, increased order volume does not automatically mean increased profitability.

The additional discount and delivery subsidy costs must be evaluated before expanding the offer.

---

## 💡 Business Recommendations

Based on the analysis, the following actions are recommended:

1. **Avoid blanket expansion:** Do not expand late-night operations across all cities without validating profitability.

2. **Optimize city-level operations:** Prioritize Bengaluru for controlled improvement experiments because it is closest to break-even.

3. **Review high-loss locations:** Investigate store-level costs and rider utilization in Gurugram and Hyderabad.

4. **Optimize rider allocation:** Align rider availability with actual late-night demand to reduce delivery costs.

5. **Evaluate promotional spending:** Measure the incremental contribution from free-delivery campaigns after accounting for subsidies.

6. **Run targeted experiments:** Test different operating hours, delivery fees, and promotional strategies before making large-scale decisions.

---

## 🧹 Data Cleaning & Preparation

The original dataset contained approximately 340,249 order records.

The cleaning process included:

- Removing 1,133 exact duplicate records.
- Resolving duplicate order IDs using source-system priority.
- Standardizing city names.
- Handling mixed UTC and IST timestamps.
- Separating test orders from business analysis.
- Identifying invalid and negative-value records.
- Filtering delivered orders for profitability analysis.
- Converting timestamps into Indian Standard Time for night-period analysis.

**Final cleaned dataset: 336,547 unique orders.**

The raw source data is excluded from this public repository. The processed dataset is included for reproducibility.

---

## 📁 Project Structure

```text
Zippto-Night-Owl-Analytics/
│
├── dashboard/
│   └── app.py
│
├── data/
│   └── processed/
│       └── orders_cleaned.csv
│
├── notebooks/
│   └── Zippto_Analysis.ipynb
│
├── reports/
│   ├── CFO_Memo.md
│   └── AI_Judgment.md
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 📈 Interactive Dashboard

The Streamlit dashboard provides an interactive view of Zippto's business performance.

### Dashboard Features

- City-level filtering
- Night order performance
- Day vs night profitability comparison
- City-wise revenue analysis
- Night contribution margin analysis
- Customer repeat behavior
- Free-delivery experiment results
- Operational performance indicators
- Data quality overview

### Access the Dashboard

**[🌙 Launch Zippto Night Owl Analytics](https://zippto-night-owl-analytics-5cotazjmhxd59kihqjn9y7.streamlit.app/)**

---

## ⚙️ Run the Project Locally

### 1. Clone the Repository

```bash
git clone https://github.com/soniyashaik29/Zippto-Night-Owl-Analytics.git
```

### 2. Navigate to the Project Folder

```bash
cd Zippto-Night-Owl-Analytics
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard will open in your browser at:

```text
http://localhost:8501
```

---

## 📑 Project Deliverables

| Deliverable | Description |
|---|---|
| Jupyter Notebook | Data cleaning, exploratory analysis, and statistical calculations |
| Streamlit Dashboard | Interactive business performance dashboard |
| CFO Memo | Business findings and strategic recommendations |
| AI Judgment Report | Critical evaluation of assumptions, limitations, and analytical decisions |
| Processed Dataset | Cleaned order-level data used in the project |

---

## ⚠️ Assumptions & Limitations

- Profitability calculations depend on the supplied cost-sheet assumptions.
- Night store fixed costs include zero-order store-nights.
- The analysis covers a limited operating period.
- Customer lifetime value is not included.
- Store-level variation may be hidden by city-level averages.
- Experiment results indicate a statistically significant difference in order frequency, but do not independently establish incremental profitability.
- Promotional subsidy costs must be considered before scaling free-delivery campaigns.

---

## 🎯 Final Conclusion

**Late-night demand exists, but demand alone does not guarantee profitability.**

Zippto's late-night operations account for 16.89% of delivered orders analyzed, yet generate a negative contribution of ₹6.68 lakh after night store fixed costs.

The business should focus on improving unit economics, optimizing rider allocation, and conducting targeted city-level experiments rather than expanding late-night operations indiscriminately.

The objective is not simply to increase orders, but to build a profitable and sustainable late-night delivery model.

---


- **GitHub:** [soniyashaik29](https://github.com/soniyashaik29)
- **Project Repository:** [Zippto Night Owl Analytics](https://github.com/soniyashaik29/Zippto-Night-Owl-Analytics)
- **Live Dashboard:** [Streamlit App](https://zippto-night-owl-analytics-5cotazjmhxd59kihqjn9y7.streamlit.app/)

---

*Built with Python, Data Analytics, Statistical Thinking, and Business Intelligence. | 2026*
