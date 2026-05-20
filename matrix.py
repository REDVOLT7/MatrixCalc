import numpy as np

def summa(A = [], B = []):
    rows = int(input('Введите количество строк:'))
    for i in range(rows):
      A.append(list(map(float, input('Введите элементы первой матрицы через пробел:').split())))
    A = np.array(A)
    for i in range(rows):
      B.append(list(map(float, input('Введите элементы второй матрицы через пробел:').split())))
    B = np.array(B)
    return (A + B)
    
def subt(A = [], B = []):
    rows = int(input('Введите количество строк:'))
    for i in range(rows):
     A.append(list(map(float, input('Введите элементы первой матрицы через пробел:').split())))
    A = np.array(A)
    for i in range(rows):
     B.append(list(map(float, input('Введите элементы второй матрицы через пробел:').split())))
    B = np.array(B)
    return A - B

def multi(A = [], B = []):
    rows = int(input('Введите количество строк первой матрицы:'))
    for i in range(rows):
     A.append(list(map(float, input('Введите элементы первой матрицы через пробел:').split())))
    A = np.array(A)
    rows = int(input('Введите количество строк второй матрицы:'))
    for i in range(rows):
     B.append(list(map(float, input('Введите элементы второй матрицы через пробел:').split())))
    B = np.array(B)
    return A * B
    
def det(A = []):
    rows = int(input('Введите количество строк матрицы:'))
    for i in range(rows):
     A.append(list(map(float, input('Введите элементы матрицы через пробел:').split())))
    A = np.array(A)
    return np.linalg.det(A)


def transp(A = []):
    rows = int(input('Введите количество строк матрицы:'))
    for i in range(rows):
     A.append(list(map(float, input('Введите элементы матрицы через пробел:').split())))
    A = np.array(A)
    return A.T
    
def deg(A = []):
    rows = int(input('Введите количество строк матрицы:'))
    for i in range(rows):
     A.append(list(map(float, input('Введите элементы матрицы через пробел:').split())))
    A = np.array(A)
    b = int(input('Введите степень:'))
    return A ** b
    
actions = {
 'summa': 'сложение матриц',
 'subt': 'вычитание матриц',
 'multi': 'умножение матриц',
 'det': 'нахождение определителя матрицы',
 'transp': 'траспирация матрицы',
 'deg': 'возвести матрицу в степень'
 }
 
acts = {
  'summa': summa,
  'subt': subt,
  'multi': multi,
  'det': det,
  'transp': transp,
  'deg': deg
  }
   
for key, value in actions.items():
    print(f"- {key}: {value}")

act = input('Введите действие с матрицами:')

if act in acts:
    answer = acts[act]()
    print(answer)
else:
    print('неизвестная команда')