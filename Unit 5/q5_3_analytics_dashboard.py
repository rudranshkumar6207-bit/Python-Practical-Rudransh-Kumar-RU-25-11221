# Name: Rudransh Kumar
# Roll Number: RU-25-11221
# Unit: 5
# Question Number: 5.3 - Executive Business Analytics Dashboard

import numpy as np
import matplotlib.pyplot as plt


def main():
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    revenue = np.array([120, 135, 150, 145, 170, 185, 190, 210, 205, 230, 250, 275])
    expenses = np.array([85, 92, 98, 95, 110, 118, 120, 130, 128, 140, 152, 165])
    profit = revenue - expenses
    ad_spend = np.array([12, 15, 18, 16, 22, 24, 25, 30, 28, 34, 38, 42])

    categories = ["Electronics", "Clothing", "Home", "Books", "Sports"]
    category_sales = [480, 320, 260, 140, 210]

    np.random.seed(42)
    order_values = np.random.normal(loc=2500, scale=700, size=200).clip(500, 5000)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    fig.suptitle("Executive Business Analytics Dashboard (2026)", fontsize=15, fontweight="bold")

    # 1. Line Plot
    axes[0, 0].plot(months, revenue, marker="o", label="Revenue", color="#1f77b4")
    axes[0, 0].plot(months, expenses, marker="s", label="Expenses", color="#d62728")
    axes[0, 0].set_title("Monthly Revenue vs. Expenses")
    axes[0, 0].set_ylabel("Amount (in thousands)")
    axes[0, 0].grid(True, linestyle="--", alpha=0.5)
    axes[0, 0].legend()

    # 2. Scatter Plot
    axes[0, 1].scatter(ad_spend, profit, color="#2ca02c", s=70, edgecolor="black")
    axes[0, 1].set_title("Ad Spend vs. Profit")
    axes[0, 1].set_xlabel("Ad Spend (in thousands)")
    axes[0, 1].set_ylabel("Profit (in thousands)")
    axes[0, 1].grid(True, linestyle="--", alpha=0.5)

    # 3. Bar Chart
    axes[1, 0].bar(categories, category_sales, color=["#3498db", "#e67e22", "#9b59b6", "#1abc9c", "#f1c40f"])
    axes[1, 0].set_title("Category-Wise Sales")
    axes[1, 0].set_ylabel("Sales (in thousands)")
    axes[1, 0].grid(axis="y", linestyle="--", alpha=0.5)

    # 4. Histogram
    axes[1, 1].hist(order_values, bins=15, color="#34495e", edgecolor="white")
    axes[1, 1].set_title("Order-Value Distribution")
    axes[1, 1].set_xlabel("Order Value (Rs.)")
    axes[1, 1].set_ylabel("Frequency")
    axes[1, 1].grid(axis="y", linestyle="--", alpha=0.5)

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    plt.savefig("dashboard.png", dpi=200)
    print("Dashboard saved as dashboard.png")


if __name__ == "__main__":
    main()