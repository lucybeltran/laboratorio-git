# Pila estática simple
tamaño = 3
pila = [None] * tamaño
top = -1

# Insertar elemento
def push(valor):
    global top
    if top == tamaño - 1:
        print("Pila llena")
    else:
        top += 1
        pila[top] = valor
        print(f"Insertado: {valor}")

# Sacar elemento
def pop():
    global top
    if top == -1:
        print("Pila vacía")
        return None
    valor = pila[top]
    top -= 1
    print(f"Eliminado: {valor}")
    return valor

# Ejemplo de uso
push(10)
push(20)
push(30)
push(40)  # no se puede
pop()
pop()
pop()
pop()  # no se puede
