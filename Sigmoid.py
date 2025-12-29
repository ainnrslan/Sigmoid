import numpy as np
import matplotlib.pyplot as plt
import streamlit as st

st.title("Sigmoid Activation Function")

x = np.linspace(-10, 10, 400)
sigmoid = 1 / (1 + np.exp(-x))

plt.figure()
plt.plot(x, sigmoid)
plt.xlabel("Input")
plt.ylabel("Output")
plt.title("Sigmoid Function")
st.pyplot(plt)
