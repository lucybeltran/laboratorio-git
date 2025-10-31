# Pila estática en Python
class Pila:
    def __init__(self, tamaño):
        self.tamaño = tamaño
        self.items = [None] * tamaño  # lista fija
        self.top = -1  # índice del elemento superior

    # Ver si la pila está vacía
    def esta_vacia(self):
        return self.top == -1

    # Ver si la pila está llena
    def esta_llena(self):
        return self.top == self.tamaño - 1

    # Insertar elemento
    def push(self, valor):
        if self.esta_llena():
            print("La pila está llena, no se puede insertar")
        else:
            self.top += 1
            self.items[self.top] = valor
            print(f"Insertado: {valor}")

    # Sacar elemento
    def pop(self):
        if self.esta_vacia():
            print("La pila está vacía, no se puede sacar")
            return None
        else:
            valor = self.items[self.top]
            self.items[self.top] = None
            self.top -= 1
            print(f"Eliminado: {valor}")
            return valor

    # Ver el elemento superior
    def peek(self):
        if self.esta_vacia():
            print("La pila está vacía")
            return None
        else:
            return self.items[self.top]

# Ejemplo de uso
pila = Pila(3)
pila.push(10)
pila.push(20)
pila.push(30)
pila.push(40)  # no se puede insertar
print("Elemento superior:", pila.peek())
pila.pop()
pila.pop()
pila.pop()
pila.pop()  # no se puede sacar
