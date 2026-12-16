
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

df = pd.read_excel("ML_3.xlsx")

X = df[['X1', 'X2']]
Y = df['Y']

model = LinearRegression()
model.fit(X, Y)

w0 = model.intercept_
w1, w2 = model.coef_

print("Regression Equation:")
print(f"Y = {w0:.2f} + {w1:.2f}X1 + {w2:.2f}X2")

x1_range = np.linspace(X['X1'].min(), X['X1'].max(), 20)
x2_range = np.linspace(X['X2'].min(), X['X2'].max(), 20)

X1, X2 = np.meshgrid(x1_range, x2_range)

Y_pred = w0 + w1 * X1 + w2 * X2

fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

ax.scatter(
    X['X1'], X['X2'], Y,
    color='red', s=70, label='Actual Data'
)

ax.plot_surface(
    X1, X2, Y_pred,
    alpha=0.5, cmap='viridis'
)

ax.set_xlabel('X1')
ax.set_ylabel('X2')
ax.set_zlabel('Y')
ax.set_title('Multiple Linear Regression')

ax.legend()
plt.show()

print("R-squared:", model.score(X, Y))
