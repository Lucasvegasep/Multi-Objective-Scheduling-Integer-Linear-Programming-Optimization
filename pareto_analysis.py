import matplotlib.pyplot as plt

def plot_pareto_frontier(profit, satisfaction):
    """
    Visualizes the trade-off between Profit and Satisfaction.
    Reference: STRAT-MOD-002
    """
    plt.plot(profit, satisfaction, marker='o', linestyle='-', color='g')
    plt.title('Pareto Frontier: Profit vs. Student Satisfaction')
    plt.xlabel('Total Profit Margin ($)')
    plt.ylabel('Satisfaction Score')
    plt.grid(True)
    plt.show()

# Data from Instance 2 findings
profit_data = [80000, 140000, 200000, 260000, 308000]
satisfaction_data = [173, 171, 168, 165, 153]
# plot_pareto_frontier(profit_data, satisfaction_data)
