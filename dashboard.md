# Duka Electronics interactive dashboard

**Interactive dashboard:** Open [`dashboard.html`](dashboard.html) after downloading the repository, or publish it with GitHub Pages.

The dashboard includes total revenue, distinct order count and average order value; a date-range filter; a sales-channel dropdown; a monthly revenue trend; sorted branch and product revenue bars; insight titles; and a source note. It uses the PLP practical colours `#8E0000` and `#0BA184`.

## Dashboard evidence

![Scorecards and monthly trend](figures/dashboard_1.png)

![Branch and product breakdowns](figures/dashboard_2.png)

## Data and definitions

- Source: Duka Electronics sales dataset, 1 January to 29 June 2026.
- Revenue: `quantity × unit_price`.
- Orders: distinct `order_id` count.
- Average order value: total revenue divided by distinct orders.
- The dashboard filters all scorecards and charts by the selected date range and channel.

## Publish

Enable GitHub Pages for the repository (Settings → Pages → Deploy from a branch → `main` → `/ (root)`). The dashboard will then be available at `https://nicolemuthee.github.io/plp-da-a4-student-eda-and-board-report/dashboard.html`.
