
import time

def tache1():
    print("Début de la tâche 1")
    time.sleep(3)
    print("Fin de la tâche 1")

def tache2():
    print("Début de la tâche 2")
    time.sleep(2)
    print("Fin de la tâche 2")

debut = time.perf_counter()

tache1()
tache2()

fin = time.perf_counter()

print("Temps total :", round(fin - debut, 2), "secondes")
