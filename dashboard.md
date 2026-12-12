# Duka Electronics interactive sales dashboard

**Dashboard:** [Open the interactive dashboard](https://nicolemuthee.github.io/plp-da-a4-student-eda-and-board-report/dashboard.html) after GitHub Pages is enabled.

The dashboard includes total revenue, distinct order count and average order value scorecards; a date-range control; a channel dropdown; a monthly revenue trend; and sorted branch and product revenue bars. It uses the PLP practical colours `#8E0000` and `#0BA184`.

## Evidence screenshots

![Dashboard scorecards and monthly trend](figures/dashboard_1.png)

![Branch and product breakdowns](figures/dashboard_2.png)

The repository workflow generates both PNG screenshots and `student_performance.csv` automatically after a push. You can also rebuild them locally with `python generate_data.py` followed by `python build_dashboard.py`.

## Data and definitions

- Source: Duka Electronics sales dataset, 1 January to 29 June 2026.
- Revenue: `quantity × unit_price`.
- Orders: distinct `order_id` count.
- Average order value: total revenue divided by distinct orders.

## Publish with GitHub Pages

In the repository, open **Settings → Pages**, select **Deploy from a branch**, choose **main** and **/(root)**, then Save. The dashboard link above will work once deployment completes.
