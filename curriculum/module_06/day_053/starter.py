import matplotlib.pyplot as plt
import pandas as pd


def plot_rebased(prices):
    fig, ax = plt.subplots(figsize=(9, 4))
    # Rebase, draw one line per column, add a legend
    return ax


prices = pd.DataFrame({"A": [50.0, 55.0, 60.0], "B": [200.0, 190.0, 210.0]})
ax = plot_rebased(prices)
