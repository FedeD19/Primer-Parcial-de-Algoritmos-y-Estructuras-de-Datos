from queue_ import Queue
from list_ import List

class Superhero:
    def __init__(self, name, alias, real_name, bio, first_appearance, is_villain):
        self.name = name
        self.alias = alias
        self.real_name = real_name if real_name is not None else "Desconocido"
        self.bio = bio
        self.first_appearance = first_appearance
        self.is_villain = is_villain

    def __str__(self):
        return f"{self.name} - {self.alias} - {self.real_name} - {self.first_appearance} - {self.is_villain}"

def by_name(item):
    return item.name

def by_real_name(item):
    return item.real_name

def by_first_appearance(item):
    return item.first_appearance

from super_heroes_data import superheroes

lista_superheroes = List()
lista_superheroes.add_criterion('name', by_name)
lista_superheroes.add_criterion('real_name', by_real_name)
lista_superheroes.add_criterion('first_appearance', by_first_appearance)

for hero in superheroes:
    print(hero['name'])
    lista_superheroes.append(Superhero(hero['name'], hero['alias'], hero['real_name'], hero['short_bio'], hero['first_appearance'], hero['is_villain']))


#Ejercicio 1

#lista simple de 15 superheroes
heroes_simples = ["Iron Man", "Captain America", "Thor", "Hulk", "Black Widow", "Hawkeye", "Spider-Man", "Black Panther", "Doctor Strange", "Ant-Man", "Scarlet Witch", "Vision", "War Machine", "Falcon", "Wolverine"]

def buscar_cpt_america(lista, indice=0):
    if indice >= len(lista):
        return False
    if lista[indice] == "Captain America":
        return True
    return buscar_cpt_america(lista, indice +1)

def listado_recursivo(lista, indice=0):
    if indice >= len(lista):
        return
    print(f"{indice + 1}. {lista[indice]}")
    return listado_recursivo(lista, indice + 1)

#Ejercicio 2 (usando super_heroes_data)
def listado_ordenado(lista):
    lista.sort_by_criterion('name')
    lista.show()

def buscar_personaje_por_nombre(lista, nombre):
    indice = lista.search(nombre, criterion="name")
    if indice is not None:
        print(f"{nombre} encontrado en la posición {indice}")
    else:
        print(f"{nombre} no se encontró en la lista")

def listar_villanos(lista):
    for hero in lista:
        if hero.is_villain:
            print(hero)

def villanos_pre1980(lista):
    cola_villanos = Queue()
    for hero in lista:
        if hero.is_villain:
            cola_villanos.arrive(hero)
    print("Villanos que aparecen antes de 1980: ")
    cantidad = cola_villanos.size()
    for i in range(cantidad):
        villano = cola_villanos.attention()
        if villano.first_appearance < 1980:
            print(villano)
        cola_villanos.arrive(villano)

def modificar_nombre_antman(lista):
    lista.sort_by_criterion('name')
    indice = lista.search("Ant Man", criterion="name")
    if indice is not None:
        lista[indice].real_name = "Scott Lang"
        print(f"Modificado: {lista[indice]}")
    else:
        print("Ant Man no se ha encontrado")

def mostrar_bio_palabras(lista, palabra):
    lista.filter_contain_on_bio(palabra)

def eliminar_hero(lista, nombre):
    eliminado = lista.delete_value(nombre, criterion="name")
    if eliminado is not None:
        print(f"Eliminado: {eliminado}")
    else:
        print(f"{nombre} no se ha encontrado")


#Ejecución del programa
#Ejercicio 1
encontrado = buscar_cpt_america(heroes_simples)
print(encontrado)

listado_recursivo(lista_superheroes)


#Ejercicio 2
listado_ordenado(lista_superheroes)

buscar_personaje_por_nombre(lista_superheroes, "The Thing")
buscar_personaje_por_nombre(lista_superheroes, "Rocket Raccoon")

listar_villanos(lista_superheroes)

villanos_pre1980(lista_superheroes)

lista_superheroes.filter_start_with(("Bl", "G", "My", "W"))

lista_superheroes.sort_by_criterion('real_name')
lista_superheroes.show()

lista_superheroes.sort_by_criterion('first_appearance')
lista_superheroes.show()

modificar_nombre_antman(lista_superheroes)

mostrar_bio_palabras(lista_superheroes, ["time-traveling", "suit"])

eliminar_hero(lista_superheroes, "Electro")
eliminar_hero(lista_superheroes, "Baron Zemo")