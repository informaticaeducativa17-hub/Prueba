import matematicas.aritmetica as mat_ari
import matematicas.estadistica
from matematicas.trigonometria import seno as se, tangente as tg


resultado_suma = mat_ari.sumar(10, 5)
print("La suma es:", resultado_suma)


promedio_notas = matematicas.estadistica.media([9, 7, 5])
print(f"El promedio del alumno es: {promedio_notas}")


seno_res = se(45)
print(f"Resultado de seno de 45 grados a radianes: {seno_res}")

tangente_res = tg(45)
print(f"Resultado de tangente de 45 grados a radianes: {tangente_res}")