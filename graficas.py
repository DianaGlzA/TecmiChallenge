# Grafica de satisfacción de empleados 
import pandas as pd
import matplotlib.pyplot as plt
data = {
    "preguntas": list(range(1, 11)),
    "satisfaccion": [0.905, 0.953, 0.905, 0.762, 0.952, 0.953, 0.857, 0.810, 0.762, 0.905],
    "insatisfaccion": [0.095, 0.048, 0.095, 0.238, 0.048, 0.048, 0.143, 0.190, 0.238, 0.095]
}

df = pd.DataFrame(data)

df.plot(x="preguntas", kind="bar")
plt.title("Nivel de satisfacción por pregunta")
plt.ylabel("Proporción")
plt.xlabel("Pregunta")
plt.legend(["Satisfacción", "Insatisfacción"])
plt.ylim(0, 1)
plt.tight_layout()
plt.show()