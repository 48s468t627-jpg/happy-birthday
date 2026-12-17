import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

st.markdown(
    "<h1 style='text-align:center; color:#FF69B4;'>生日快樂 🎂</h1>",
    unsafe_allow_html=True
)

# 愛心方程式
x = np.linspace(-2, 2, 500)
y = np.linspace(-2, 2, 500)

X, Y = np.meshgrid(x, y)

Z = (X**2 + Y**2 - 1)**3 - X**2 * Y**3

fig, ax = plt.subplots()

# 填滿粉紅色
ax.contourf(X, Y, Z, levels=[Z.min(), 0],
            colors=["pink"])

# 愛心輪廓
ax.contour(X, Y, Z, levels=[0], colors="red")

ax.set_aspect("equal")
ax.axis("off")

st.pyplot(fig)

st.markdown(
    "<h3 style='text-align:center;'>祝妳天天開心美麗，所有願望都能實現 ❤️</h3>",
    unsafe_allow_html=True
)
