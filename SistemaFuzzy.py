import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Entradas e Saídas
temperatura = ctrl.Antecedent(np.arange(0, 41, 1), 'temperatura')
humidade = ctrl.Antecedent(np.arange(0, 101, 1), 'humidade')
numPessoas = ctrl.Antecedent(np.arange(0, 21, 1), 'numPessoas')
velocidade = ctrl.Consequent(np.arange(0, 101, 1), 'velocidade')

# Funções de pertinência
temperatura.automf(names=['baixa', 'media', 'alta'])
humidade.automf(names=['baixa', 'media', 'alta'])
numPessoas.automf(names=['baixo', 'medio', 'alto'])
velocidade.automf(names=['baixa', 'media', 'alta'])

# Regras
regra1 = ctrl.Rule(temperatura['alta'] & humidade['alta'] & numPessoas['alto'], velocidade['alta'])
regra2 = ctrl.Rule(temperatura['media'] & humidade['media'] & numPessoas['baixo'], velocidade['baixa'])
regra3 = ctrl.Rule(temperatura['baixa'], velocidade['baixa'])
regra4 = ctrl.Rule(temperatura['alta'] & humidade['baixa'], velocidade['media'])
regra5 = ctrl.Rule(temperatura['alta'] & humidade['media'] & numPessoas['baixo'], velocidade['media'])
regra6 = ctrl.Rule(temperatura['alta'] & humidade['baixa'] & numPessoas['alto'], velocidade['media'])
regra7 = ctrl.Rule(temperatura['alta'] & humidade['media'] & numPessoas['alto'], velocidade['alta'])
regra8 = ctrl.Rule(temperatura['media'] & humidade['alta'] & numPessoas['alto'], velocidade['media'])
regra9 = ctrl.Rule(temperatura['media'] & humidade['media'] & numPessoas['medio'], velocidade['baixa'])
regra10 = ctrl.Rule(temperatura['media'] & humidade['media'] & numPessoas['alto'], velocidade['media'])

# Sistema de controle
sistemaControle = ctrl.ControlSystem([regra1, regra2, regra3, regra4, regra5, regra6, regra7, regra8, regra9, regra10])
simulador = ctrl.ControlSystemSimulation(sistemaControle)

# Teste
simulador.input['temperatura'] = 35
simulador.input['humidade'] = 85
simulador.input['numPessoas'] = 20

simulador.compute()

print(f"Velocidade ventilador: {simulador.output['velocidade']:.2f}%")

# Plotando gráficos
velocidade.view(sim=simulador)
plt.savefig('grafico_velocidade.png')