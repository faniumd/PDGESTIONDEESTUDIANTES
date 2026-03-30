import json


estudianteslist = []

def agregar_estudiantes():
   
    global estudianteslist 
    
    while True:
        print("\n---- Registro de Estudiantes ----")
        nombre = input("Nombre: ").strip()
        id_estu = input("ID: ").strip()
        edad = input("Edad: ").strip()
        programa = input("Programa: ").strip()

        nuevo_estudiante = {
            "id": id_estu,
            "nombre": nombre,
            "edad": edad,
            "programa": programa
        }
        
        estudianteslist.append(nuevo_estudiante)
        print(f" Estudiante {nombre} agregado.")
        
        continuar = input("¿Desea continuar? (s/n): ").lower().strip()
        if continuar != "s":
            break

def mostrar_estudiantes():
    print("\n--- Lista de Estudiantes ---")
    if not estudianteslist:
        print("No hay estudiantes registrados.")
        return

    for i, est in enumerate(estudianteslist, start=1):
        print(f"{i}. Nombre: {est['nombre']} | Edad: {est['edad']} | ID: {est['id']} | Programa: {est['programa']}")

def buscarid_estu():
    id_buscar = input("Introduce el ID a buscar: ").strip()
    for est in estudianteslist:
        if est["id"] == id_buscar:
            print(f"Encontrado: {est}")
            return
    print("Estudiante no encontrado.")

def eliminar_estud():
    global estudianteslist
    id_eliminar = input("Introduce el ID del estudiante a eliminar: ").strip()
    # Filtramos la lista para quitar al estudiante con ese ID
    nueva_lista = [est for est in estudianteslist if est["id"] != id_eliminar]
    
    if len(nueva_lista) < len(estudianteslist):
        estudianteslist = nueva_lista
        print(" Estudiante eliminado con éxito.")
    else:
        print(" No se encontró ningún estudiante con ese ID.")


def actualizar_estud():
 global estudianteslist
 print("\n  ── Actualizar Estudiante──")
 
 print("Actualizar Estudiantes")     
 nombreA=input(" ingrese el nombre a actualiziar del estudiante:").lower().strip()
 for est in estudianteslist:
        if est["nombre"] == nombreA:
            print(f"Encontrado: {est}")
            print(f"que desea actualizar del estudiante: {est} ?")
            print("la edad.1")
            print("el codigo.2")
            print("su nombre.3")
            print("volver al menu principal.4")
            
        while True:
            opci=input("ingrese una opcion:___")
            if opci== "1":
                nueva_edad=input("Ingrese la nueva edad:__")
                est["edad"]=nueva_edad
                print("la nueva edad del estudiante{est} es :",nueva_edad)

            elif opci=="2":
               nueva_code=input("Ingrese el nuevo code:__")
               est["codigo"]=nueva_code
               print("el nuevo codigo del estudiante{est} es :",nueva_code)

            elif opci=="3":
               nueva_nombre=input("Ingrese el nuevo nombre:__")
               est["nombre"]=nueva_nombre
               print("el nuevo nnombre del estudiante{est} es :",nueva_nombre)

            elif opci=="4":
                mostrar_menu()
                break

            else:
             print("opcion no valida")

 else:
        print("Estudiante no encontrado.") 
 

   
 
def mostrar_menu():
    print("\n========== MENÚ DE GESTIÓN DE ESTUDIANTES ==========")
    print("1. Agregar estudiante")
    print("2. Mostrar lista de estudiantes")
    print("3. Buscar estudiante por ID")
    print("4. Actualizar información ")
    print("5. Eliminar un estudiante por ID")
    print("6. Salir")
    print("====================================================")

     


def main():
    while True:
        mostrar_menu()
        opc = input("Elige una opción (1-6): ").strip()
        
        if opc == "1":
            agregar_estudiantes()
        elif opc == "2":
            mostrar_estudiantes()
        elif opc == "3":
            buscarid_estu()
        elif opc == "4":
            actualizar_estud()
        elif opc == "5":
            eliminar_estud()
        elif opc == "6":
            print("\nCerrando el sistema. ¡Hasta luego!")
            break
        else:
            print("⚠ Opción no válida.")

if __name__ == "__main__":
    main()
