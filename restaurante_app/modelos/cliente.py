class Cliente:
    def __init__(self, codigo, nombre, telefono):
        self.codigo = codigo
        self.nombre = nombre
        # Usamos texto para conservar el cero inicial.
        self.telefono = telefono

    def actualizar_telefono(self, nuevo_telefono):
        self.telefono = nuevo_telefono

    def __str__(self):
        return f"{self.codigo} - {self.nombre} - Tel. {self.telefono}"
