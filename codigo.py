import threading

contador = 0

def incrementar():
    global contador
    for _ in range(100000):
        contador += 1

hilos = [threading.Thread(target=incrementar) for _ in range(10)]
for h in hilos: h.start()
for h in hilos: h.join()

print("Valor final:", contador)
