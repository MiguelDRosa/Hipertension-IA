
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
class RegresionPresionArterial:
    def __init__(self):
        self.data = None 
        self.modelo = LogisticRegression(solver = 'lbfgs') #investigar que hace ese solver
        # otro solvers son:
        # 'lblinear' (Regularización l1)
        # 'sag' (sigmoidal augmented gradient)
        self.X_train=[]
        self.X_test=[]
        self.Y_train=[]
        self.Y_test=[]
 

    def read_data(self, filepath =r"./dataset/Dataset_Oficial.csv" ):
        self.data = pd.read_csv(filepath, delimiter=',')
        presion_art_x = self.data['tension_arterial'].values.reshape(-1,1)
        riesgo_hiper_y = self.data['riesgo_hipertension'].values
        self.X_train, self.X_test, self.Y_train, self.Y_test = train_test_split(presion_art_x, riesgo_hiper_y, test_size=0.2, random_state=42)

        # el modelo aprenderá las distintas clases que existan en esa columma

    def entrenar_modelos(self):
        self.modelo.fit(self.X_train, self.Y_train)

    def graficar(self):
        plt.scatter(self.X_train, self.Y_train, color = 'black')
        sorted_indices = np.argsort(self.X_test.ravel())
        X_sorted = self.X_test[sorted_indices]
        plt.plot(X_sorted, self.modelo.predict_proba(X_sorted)[:, 1], color='purple', label='PA vs % Hipertensión')
        #[:, 1] es como hacer [0][1] pero para todas las filas, osea te quedas solo con la clase 1
        #usa el modelo de regresion log entrenado para predecir la probabilidad de cada clase
        #En regresion logistica el modelo no predice un numero continuo, como en la regresión lineal
        #sino que predice una clase, clase 0= no tiene riesgo de hipertensión, clase 1= no tiene riesgo de hipertension
        #grafica (sigmoide logistica) 
        plt.plot(X_sorted, np.ones(len(X_sorted)), color='green', linestyle='dashed')
        plt.text(0, 0.95, 'Probabilidad del 100%', ha='left', va='bottom', color='green')
        #el 0 es la posición horizontal del texto en la grafica x= 0
        #el 0.95 es la posición vertical del texto en la grafica y = 0.95
        plt.plot(X_sorted, np.zeros(len(X_sorted)), color='red', linestyle='dashed')
        plt.text(100, 0, 'Probabilidad del 0%', ha='right', va='bottom', color='red')

        plt.plot(X_sorted, np.ones(len(X_sorted))*0.5, color='orange', linestyle='dashed')
        plt.text(0, 0.5, 'Probabilidad del 50%', ha='left', va='top', color='orange')
        # Títulos de la gráfica
        plt.title('Gráfica de presión vs riesgo de hipertensión')
        plt.legend(loc='center right')

        

    def inferencia(self, presion_input):
        proba = self.modelo.predict_proba(np.array(presion_input).reshape(1, -1))[0][1]
        return proba