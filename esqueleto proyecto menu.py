class Comida:
    def __init__(self, nombre, precio, peso):
        self.nombre = nombre
        self.precio = precio
        self.peso = peso
        
    def mostrar(self):
        return f"{self.nombre} - Bs {self.precio} ({self.peso}g)"


class Menu:
    def __init__(self, tipo):
        self.tipo = tipo
        self.comidas = []
        
    def agregar_comida(self, comida):
        self.comidas.append(comida)
        
    def mostrar_menu(self):
        print(f"\n--- MENU DE {self.tipo.upper()} ---")
        if len(self.comidas) == 0:
            print("(VACÍO)")
        else:
            for i, comida in enumerate(self.comidas, start=1):
                print(f"{i}. {comida.mostrar()}")


class Factura:
    def __init__(self):
        self.items = []

    def agregar_item(self, comida):
        self.items.append(comida)

    def mostrar_factura(self):
        print("\n--- FACTURA ---")
        total = 0
        
        if len(self.items) == 0:
            print("(No hay pedidos)")
        else:
            for comida in self.items:
                print(f"- {comida.nombre}: Bs {comida.precio}")
                total += comida.precio
            
            print(f"Total: Bs {total}")


class SistemaPedido:
    def __init__(self):
        self.menus = {
            "desayuno": Menu("desayuno"),
            "almuerzo": Menu("almuerzo"),
            "cena": Menu("cena"),
        }
        
        # LISTA EXTENSA DE COMIDAS
        self.comidas_disponibles = [

            # DESAYUNO (8)
            Comida("Tostadas", 8, 80),
            Comida("Huevos revueltos", 12, 120),
            Comida("Panqueques", 14, 150),
            Comida("Sándwich de jamón", 10, 120),
            Comida("Avena", 9, 200),
            Comida("Jugo de naranja", 7, 300),
            Comida("Café", 5, 150),
            Comida("Empanada de queso", 6, 90),

            # ALMUERZO (10)
            Comida("Pollo a la plancha", 25, 300),
            Comida("Carne asada", 35, 350),
            Comida("Spaghetti", 26, 300),
            Comida("Arroz con pollo", 22, 350),
            Comida("Sopa de maní", 18, 250),
            Comida("Pique macho", 32, 450),
            Comida("Silpancho", 28, 400),
            Comida("Lomo saltado", 30, 350),
            Comida("Ensalada completa", 20, 250),
            Comida("Hamburguesa especial", 27, 280),

            # CENA (10)
            Comida("Pizza mediana", 30, 300),
            Comida("Lasagna", 28, 350),
            Comida("Tacos", 22, 200),
            Comida("Hotdog especial", 18, 200),
            Comida("Burrito", 20, 250),
            Comida("Churrasco", 36, 400),
            Comida("Sopa de verduras", 16, 250),
            Comida("Salchipapa", 15, 300),
            Comida("Pollo frito", 24, 300),
            Comida("Cena light", 17, 200),

            # SNACKS (6)
            Comida("Papas fritas", 10, 120),
            Comida("Nachos", 14, 150),
            Comida("Empanada", 5, 80),
            Comida("Alitas BBQ", 20, 250),
            Comida("Maní salado", 6, 100),
            Comida("Hamburguesa pequeña", 14, 200),

            # BEBIDAS (6)
            Comida("Coca Cola", 8, 350),
            Comida("Agua", 5, 500),
            Comida("Jugo de piña", 7, 350),
            Comida("Limonada", 6, 350),
            Comida("Té helado", 6, 350),
            Comida("Malteada", 12, 400),
        ]
        
        self.factura = Factura()
        
        
    def mostrar_comidas_disponibles(self):
        print("\n--- COMIDAS DISPONIBLES ---")
        for i, comida in enumerate(self.comidas_disponibles, start=1):
            print(f"{i}. {comida.mostrar()}")


    def mostrar_menus(self):
        print("\n--- TODOS LOS MENÚS ---")
        for menu in self.menus.values():
            menu.mostrar_menu()


    def agregar_comida_a_menu(self):
        self.mostrar_comidas_disponibles()

        try:
            num = int(input("Seleccione una comida por número: ")) - 1
        except ValueError:
            print("Debe ingresar un número válido.")
            return
        
        if 0 <= num < len(self.comidas_disponibles):
            tipo = input("¿A qué menú agregarla? (desayuno/almuerzo/cena): ").lower()
            
            if tipo in self.menus:
                comida = self.comidas_disponibles[num]
                self.menus[tipo].agregar_comida(comida)
                print("Comida agregada al menú.")
            else:
                print("Menú inválido.")
        else:
            print("Opción inválida.")


    def pedir_comida(self):
        tipo = input("¿De qué menú desea pedir? (desayuno/almuerzo/cena): ").lower()
        
        if tipo in self.menus:
            menu = self.menus[tipo]

            if len(menu.comidas) == 0:
                print("Este menú está vacío.")
                return
            
            menu.mostrar_menu()

            try:
                opcion = int(input("Elija una comida: ")) - 1
            except ValueError:
                print("Debe ingresar un número válido.")
                return
            
            if 0 <= opcion < len(menu.comidas):
                comida = menu.comidas[opcion]
                self.factura.agregar_item(comida)
                print("Comida agregada a la factura.")
            else:
                print("Opción inválida.")
        else:
            print("Menú inválido.")


    def ejecutar(self):
        while True:
            print("\n== SISTEMA DE PEDIDO DE COMIDA ==")
            print("1. Agregar comida al menú")
            print("2. Mostrar menús")
            print("3. Hacer un pedido")
            print("4. Ver factura")
            print("5. Salir")
            
            opcion = input("Seleccione una opción: ")
            
            if opcion == "1":
                self.agregar_comida_a_menu()
            elif opcion == "2":
                self.mostrar_menus()
            elif opcion == "3":
                self.pedir_comida()
            elif opcion == "4":
                self.factura.mostrar_factura()
            elif opcion == "5":
                print("Gracias por usar el sistema.")
                break
            else:
                print("Opción inválida.")


# Ejecutar sistema
sistema = SistemaPedido()
sistema.ejecutar()
