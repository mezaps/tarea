import numpy as np
import streamlit as st
import pandas as pd

st.write(''' # Predicción calificación  ''')
st.image("calif.jpg", caption="Predicción de calificación de una persona.")

st.header('Datos')

def user_input_features():
  # Entrada
  Horasestudiadas = st.number_input('STHOURS:', min_value=0, max_value=100, value = 0, step = 1)
  Horasdesueño = st.number_input('SLEEP:',  min_value=0, max_value=1, value = 0, step = 1)
  Porcentajedeasistencia = st.number_input('ATTEND:', min_value=0, max_value=230, value = 0, step = 1)
  Calificaciónanterior = st.number_input('CALIF:', min_value=0, max_value=140, value = 0, step = 1)


  user_input_data = {'CALIF': Calificaciónanterior,
                     'STHOURS': Horasestudiadas,
                     'SLEEP': Horasdesueño,
                     'ATTEND': Porcentajedeasistencia,
                     }

  features = pd.DataFrame(user_input_data, index=[0])

  return features

df = user_input_features()

datos =  pd.read_csv('student_exam_scores.csv', encoding='latin-1')
X = datos.drop(columns='exam_score')
y = datos['exam_score']

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.30, random_state=1613090)
LR = LinearRegression()
LR.fit(X_train,y_train)

b1 = LR.coef_
b0 = LR.intercept_
prediccion = b0 + b1[0]*df['STHOURS'] + b1[1]*df['SLEEP'] + b1[2]*df['ATTEND'] + b1[3]*df['CALIF']

st.subheader('Cálculo calificación')
st.write('La calificación de la perosna es ', prediccion)
