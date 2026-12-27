# 🌙 Zippto Night Owl Analytics

### Are Late-Night Orders Making or Losing Money?

A business performance analytics project investigating the profitability of late-night food delivery operations between **12 AM and 4 AM IST**.

## 🎯 Business Problem

Zippto wants to understand whether late-night delivery operations generate sustainable profits or create financial losses.

This project analyzes order behavior, revenue, operating costs, city-level performance, customer retention, and a free-delivery experiment to support data-driven business decisions.

## 🛠️ Tools & Technologies

- Python
- Pandas
- NumPy
- Jupyter Notebook
- Streamlit
- Plotly
- Statistical hypothesis testing
- Git and GitHub

## 📊 Key Findings

| Metric                       |     Result |
| ---------------------------- | ---------: |
| Total cleaned unique orders  |    336,547 |
| Delivered orders             |    316,981 |
| Night orders                 |     29,343 |
| Night order share            |     16.89% |
| Day AOV                      |    ₹575.30 |
| Night AOV                    |    ₹475.08 |
| Night repeat customer rate   |     85.72% |
| Night contribution per order |    −₹22.78 |
| Total night operating loss   | ₹6.68 lakh |

## 🧪 Free Delivery Experiment

The free-delivery group generated a **14.86% increase in night orders per assigned customer** compared with the control group.

The difference was statistically significant (p < 0.001).

However, increased order volume does not necessarily mean increased profitability.

## 💡 Business Recommendation

Avoid blanket expansion of late-night operations.

Instead:

- Optimize store and rider operating costs.
- Conduct targeted city-level experiments.
- Evaluate promotions using contribution profit.
- Improve performance before scaling night operations.

## 📁 Project Structure

```text
Zippto_Night_Owl/
│
├── data/
│   ├── raw/
│   └── processed/
│       └── orders_cleaned.csv
│
├── notebooks/
├── src/
├── dashboard/
│   └── app.py
│
├── reports/
│   ├── CFO_Memo.md
│   └── AI_Judgment.md
│
└── README.md
```

## ▶️ Run the Dashboard Locally

Install dependencies:

```bash
pip install pandas streamlit plotly
```

Run:

```bash
streamlit run dashboard/app.py
```

## 📌 Project Deliverables

- Data cleaning and quality validation
- Night versus day unit economics
- City-level profitability analysis
- Customer behavior analysis
- Free-delivery experiment evaluation
- Interactive Streamlit dashboard
- CFO decision memo
- AI judgment and limitations

## 👩‍💻 Author

**Soniya Shaik**

B.Tech — Computer Science (AI & ML)

Data Analytics | Python | SQL | Power BI | Machine Learning

---

_Zippto Night Owl Analytics — Business Performance Analysis, 2026._
