# Student performance EDA and Duka Electronics board report

## Engagements

1. **County education office:** exploratory analysis of 1,200 students to guide a learner-support programme.
2. **Duka Electronics board:** a one-page report and dashboard on sales in the first half of 2026.

## How to run

```bash
pip install -r requirements.txt jupyter
python generate_data.py
jupyter notebook
```

Run `student_eda.ipynb` and `board_report.ipynb` from top to bottom.

## Five key EDA insights

1. 99 of 1,200 learners (8.3%) are At Risk.
2. The At Risk share is 21.2% in the lowest study-hour quartile and 0.3% in the highest.
3. 24.2% of learners below 70% attendance are At Risk, against 2.6% above 85%.
4. Public-school learners are At Risk more often than private-school learners (10.9% against 1.5%), and the score gap persists across attendance and study groups.
5. County and gender make little difference; county At Risk shares run from 6.4% to 9.2%.

These are associations, not proof of cause.

## Board report

![Duka Electronics board report](reports/duka_board_report.png)

## Board Summary

Duka Electronics earned KES 71.8 million from 1,000 orders in the first half of 2026. Laptops and tablets brought in 85 percent of that money, so their availability matters more than anything else in the range. Monthly revenue peaked at KES 13.5 million in April and fell to KES 10.9 million in June. Lower laptop sales explain almost all of that fall. Nairobi remains the largest branch, with 36 percent of revenue, followed by Mombasa at 20 percent. Most money still comes through the shops, although online orders contribute 32 percent compared with 57 percent from in-store sales. For July to December, we recommend keeping laptops and tablets in stock at every branch, setting monthly laptop targets starting with Nairobi, and reviewing progress every month. Six months of records cannot tell us whether the June fall happens every year, and they do not show profit, so check margins before spending heavily.

## Dashboard

See [dashboard.md](dashboard.md) for dashboard details, evidence screenshots and publishing instructions. The dashboard source is `duka_sales.csv`; run `python build_dashboard.py` to rebuild `dashboard.html` and the screenshots.
