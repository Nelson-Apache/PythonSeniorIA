"""
Sistema de Gestión de Biblioteca
Este módulo implementa un sistema básico para gestionar libros en una biblioteca.
Incluye funcionalidades para agregar, buscar, prestar y devolver libros.
"""

from typing import List, Dict, Optional, Any
from datetime import datetime


def crear_libro(titulo: str, autor: str, isbn: str, anio: int) -> Dict[str, Any]:
    """
    Crea un diccionario representando un libro.
    
    Args:
        titulo: Título del libro
        autor: Nombre del autor
        isbn: Código ISBN del libro
        anio: Año de publicación
    
    Returns:
        Diccionario con la información del libro
    """
    return {
        'titulo': titulo,
        'autor': autor,
        'isbn': isbn,
        'anio': anio,
        'prestado': False,
        'fecha_prestamo': None
    }


def agregar_libro(biblioteca: List[Dict], libro: Dict) -> bool:
    """
    Agrega un libro a la biblioteca si no existe un libro con el mismo ISBN.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
        libro: Diccionario con información del libro a agregar
    
    Returns:
        True si se agregó exitosamente, False si ya existe
    """
    if buscar_libro_por_isbn(biblioteca, libro['isbn']):
        print(f"⚠️  El libro con ISBN {libro['isbn']} ya existe en la biblioteca.")
        return False
    
    biblioteca.append(libro)
    print(f"✓ Libro '{libro['titulo']}' agregado exitosamente.")
    return True


def buscar_libro_por_isbn(biblioteca: List[Dict], isbn: str) -> Optional[Dict]:
    """
    Busca un libro en la biblioteca por su ISBN.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
        isbn: Código ISBN a buscar
    
    Returns:
        Diccionario del libro si se encuentra, None si no existe
    """
    for libro in biblioteca:
        if libro['isbn'] == isbn:
            return libro
    return None


def buscar_libros_por_autor(biblioteca: List[Dict], autor: str) -> List[Dict]:
    """
    Busca todos los libros de un autor específico.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
        autor: Nombre del autor a buscar
    
    Returns:
        Lista de libros del autor
    """
    return [libro for libro in biblioteca if autor.lower() in libro['autor'].lower()]


def prestar_libro(biblioteca: List[Dict], isbn: str) -> bool:
    """
    Marca un libro como prestado si está disponible.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
        isbn: ISBN del libro a prestar
    
    Returns:
        True si se prestó exitosamente, False si no está disponible o no existe
    """
    libro = buscar_libro_por_isbn(biblioteca, isbn)
    
    if not libro:
        print(f"❌ No se encontró el libro con ISBN {isbn}.")
        return False
    
    if libro['prestado']:
        print(f"❌ El libro '{libro['titulo']}' ya está prestado.")
        return False
    
    libro['prestado'] = True
    libro['fecha_prestamo'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"✓ Libro '{libro['titulo']}' prestado exitosamente.")
    return True


def devolver_libro(biblioteca: List[Dict], isbn: str) -> bool:
    """
    Marca un libro como devuelto.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
        isbn: ISBN del libro a devolver
    
    Returns:
        True si se devolvió exitosamente, False si no estaba prestado o no existe
    """
    libro = buscar_libro_por_isbn(biblioteca, isbn)
    
    if not libro:
        print(f"❌ No se encontró el libro con ISBN {isbn}.")
        return False
    
    if not libro['prestado']:
        print(f"⚠️  El libro '{libro['titulo']}' no estaba prestado.")
        return False
    
    libro['prestado'] = False
    libro['fecha_prestamo'] = None
    print(f"✓ Libro '{libro['titulo']}' devuelto exitosamente.")
    return True


def listar_libros_disponibles(biblioteca: List[Dict]) -> List[Dict]:
    """
    Obtiene la lista de libros disponibles (no prestados).
    
    Args:
        biblioteca: Lista de libros en la biblioteca
    
    Returns:
        Lista de libros disponibles
    """
    return [libro for libro in biblioteca if not libro['prestado']]


def listar_libros_prestados(biblioteca: List[Dict]) -> List[Dict]:
    """
    Obtiene la lista de libros prestados.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
    
    Returns:
        Lista de libros prestados
    """
    return [libro for libro in biblioteca if libro['prestado']]


def mostrar_libro(libro: Dict) -> None:
    """
    Muestra la información de un libro de forma formateada.
    
    Args:
        libro: Diccionario con información del libro
    """
    estado = "Prestado" if libro['prestado'] else "Disponible"
    print(f"\n📚 Título: {libro['titulo']}")
    print(f"   Autor: {libro['autor']}")
    print(f"   ISBN: {libro['isbn']}")
    print(f"   Año: {libro['anio']}")
    print(f"   Estado: {estado}")
    if libro['prestado'] and libro['fecha_prestamo']:
        print(f"   Fecha de préstamo: {libro['fecha_prestamo']}")


def mostrar_estadisticas(biblioteca: List[Dict]) -> None:
    """
    Muestra estadísticas generales de la biblioteca.
    
    Args:
        biblioteca: Lista de libros en la biblioteca
    """
    total = len(biblioteca)
    disponibles = len(listar_libros_disponibles(biblioteca))
    prestados = len(listar_libros_prestados(biblioteca))
    
    print("\n" + "="*50)
    print("📊 ESTADÍSTICAS DE LA BIBLIOTECA")
    print("="*50)
    print(f"Total de libros: {total}")
    print(f"Libros disponibles: {disponibles}")
    print(f"Libros prestados: {prestados}")
    print("="*50)


def menu_principal() -> None:
    """
    Muestra el menú principal y gestiona la interacción con el usuario.
    """
    biblioteca = []
    
    # Agregar algunos libros de ejemplo
    biblioteca.append(crear_libro("Cien años de soledad", "Gabriel García Márquez", "978-0307474728", 1967))
    biblioteca.append(crear_libro("Don Quijote de la Mancha", "Miguel de Cervantes", "978-8420412146", 1605))
    biblioteca.append(crear_libro("1984", "George Orwell", "978-0451524935", 1949))
    
    while True:
        print("\n" + "="*50)
        print("📚 SISTEMA DE GESTIÓN DE BIBLIOTECA")
        print("="*50)
        print("1. Agregar libro")
        print("2. Buscar libro por ISBN")
        print("3. Buscar libros por autor")
        print("4. Prestar libro")
        print("5. Devolver libro")
        print("6. Listar libros disponibles")
        print("7. Listar libros prestados")
        print("8. Mostrar estadísticas")
        print("9. Salir")
        print("="*50)
        
        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == "1":
            print("\n--- AGREGAR LIBRO ---")
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            isbn = input("ISBN: ").strip()
            try:
                anio = int(input("Año de publicación: ").strip())
                libro = crear_libro(titulo, autor, isbn, anio)
                agregar_libro(biblioteca, libro)
            except ValueError:
                print("❌ El año debe ser un número válido.")
        
        elif opcion == "2":
            isbn = input("\nIngrese el ISBN: ").strip()
            libro = buscar_libro_por_isbn(biblioteca, isbn)
            if libro:
                mostrar_libro(libro)
            else:
                print(f"❌ No se encontró el libro con ISBN {isbn}.")
        
        elif opcion == "3":
            autor = input("\nIngrese el nombre del autor: ").strip()
            libros = buscar_libros_por_autor(biblioteca, autor)
            if libros:
                print(f"\n✓ Se encontraron {len(libros)} libro(s):")
                for libro in libros:
                    mostrar_libro(libro)
            else:
                print(f"❌ No se encontraron libros del autor '{autor}'.")
        
        elif opcion == "4":
            isbn = input("\nIngrese el ISBN del libro a prestar: ").strip()
            prestar_libro(biblioteca, isbn)
        
        elif opcion == "5":
            isbn = input("\nIngrese el ISBN del libro a devolver: ").strip()
            devolver_libro(biblioteca, isbn)
        
        elif opcion == "6":
            libros = listar_libros_disponibles(biblioteca)
            if libros:
                print(f"\n✓ Libros disponibles ({len(libros)}):")
                for libro in libros:
                    mostrar_libro(libro)
            else:
                print("\n⚠️  No hay libros disponibles.")
        
        elif opcion == "7":
            libros = listar_libros_prestados(biblioteca)
            if libros:
                print(f"\n✓ Libros prestados ({len(libros)}):")
                for libro in libros:
                    mostrar_libro(libro)
            else:
                print("\n✓ No hay libros prestados.")
        
        elif opcion == "8":
            mostrar_estadisticas(biblioteca)
        
        elif opcion == "9":
            print("\n👋 ¡Gracias por usar el sistema de biblioteca!")
            break
        
        else:
            print("\n❌ Opción no válida. Intente de nuevo.")


if __name__ == "__main__":
    menu_principal()
