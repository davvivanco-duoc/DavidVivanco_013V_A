#David Vivanco 013V A 07-07-2026

#productos = {modelo: [marca, pantalla, RAM, disco, GB de DD, procesador, video], ...]
productos = {
            '8475HD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i5', 'Nvidia GTX1050'],
            '2175HD': ['lenovo', 14, '4GB', 'SSD', '512GB', 'Intel Core i5', 'Nvidia GTX1050'],
            'JjfFHD': ['Asus', 14, '16GB', 'SSD', '256GB', 'Intel Core i7', 'Nvidia RTX2080Ti'],
            'fgdxFHD': ['HP', 15.6, '8GB', 'DD', '1T', 'Intel Core i3', 'integrada'],
            'GF75HD': ['Asus', 15.6, '8GB', 'DD', '1T', 'Intel Core i7', 'Nvidia GTX1050'],
            '123FHD': ['lenovo', 14, '6GB', 'DD', '1T', 'AMD Ryzen 5', 'integrada'],
            '342FHD': ['lenovo', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 7', 'Nvidia GTX1050'],
            'UWU131HD': ['Dell', 15.6, '8GB', 'DD', '1T', 'AMD Ryzen 3', 'Nvidia GTX1050'],
}

# #stock = {modelo: [precio, stock], ...]
stock = {
        '8475HD': [387990,10], 
        '2175HD': [327990,4], 
        'JjfFHD': [424990,1],
        'fgdxFHD': [664990,21], 
        '123FHD': [290890,32], 
        '342FHD': [444990,7],
        'GF75HD': [749990,2], 
        'UWU131HD': [349990,1], 
        'FS1230HD': [249990,0],
}


#opcion 1
def stock_marca(marca):
    total = 0
    for modelo , values in productos.items():
        if values[0].lower() == marca.lower():
            total += stock[modelo][1]
    print("Total stock: ", total)


#opcion 2
def búsqueda_precio(p_min, p_max):
    modelos= []
    for modelo, values in stock.items():
        if  p_min <=  values[0]  <= p_max:
            if stock[modelo][1] > 0:
                modelos.append(f"{productos[modelo][0]}--{modelo}")  
    if len(modelos) == 0 :            
        print("No hay notebooks en ese rango de precios")
        return
    modelos.sort()
    print(f"Los notebooks entre los precios consultas son: {modelos}")
          
#opcion 3
def actualizar_precio(modelo, p):

    for valor in stock.keys():
        if valor == modelo:
            stock[modelo][0] = p
            print(stock[modelo])
            return True
    return False

  
#menu principal
def menu():
    while True:
        print("*** MENU PRINCIPAL ***")
        print("1. Stock marca")
        print("2. Búsqueda por precio")
        print("3. Actualizar precio")
        print("4. Salir")
    
        try:
            opcion = int(input("Ingrese opción: "))            
        except ValueError:
            print("Debe ingresar solo numeros enteros")
            continue

        if opcion == 1:
            marca = input("Ingrese marca a consultar: ").strip()
            stock_marca(marca)            

        elif opcion ==2:
            while True:
                try:
                    precio_min = int(input("Ingrese precio minimo: "))
                    precio_max = int(input("Ingrese precio maximo: "))
                    break
                except ValueError:
                    print("Debe ingresar un valores enteros!!")

            búsqueda_precio(precio_min, precio_max)            

        elif opcion ==3:   
            while True:     
                modelo = input("Ingrese modelo a actualizar: ")
                precio = int(input("Ingrese precio: "))
            
                if actualizar_precio(modelo, precio):
                    print("Precio actualizado!!", stock)            

                else:
                    print("El modelo no existe!!")    

                resp = input("Desea actualizar otro precio (s/n)?: ")
                if resp.lower() == 'no' or resp.lower() == 'NO' or resp.lower() == 'No':
                    break
        
        elif opcion == 4: 
            print("Programa finalizado.")   
            break
        else:
            print("Debe seleccionar una opción válida!!")

menu()
