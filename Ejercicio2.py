# Clase Base
class Bicicleta:
    def __init__(self, modelo, precio):
        self.modelo = modelo
        # Aplicamos encapsulamiento al precio para evitar modificaciones externas
        self.__precio = precio
        
    def obtener_precio(self):
        # Método para obtener el precio de la bicicleta (ya que es privado)
        return self.__precio
    
    def describir(self):
        # Método que imprime el modelo
        print(f"Modelo de la bicicleta: {self.modelo}")
        
# Clase Hija
class BicicletaElectrica(Bicicleta):
    def __init__(self, modelo, precio, bateria):
        # Usamos super() para llamar al constructor de la clase base e inicializar los atributos heredados
        super().__init__(modelo, precio)
        # E incorporamos el nuevo atributo específico de la bicicleta eléctrica
        self.bateria = bateria
        
# --- Validacion del código ---

# Instanciamos un objeto de la clase BicicletaElectrica
mi_bici = BicicletaElectrica("BiciElectro 3000", 1200, "5000Ah")

# Mostramos el precio por pantalla llamando al metodo correspondiente
print(f"Precio de la bicicleta: {mi_bici.obtener_precio()}")

# Ejecutamos su método describir() heredado de la clase base para mostrar el modelo de la bicicleta
mi_bici.describir()    