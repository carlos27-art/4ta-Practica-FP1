from collections import namedtuple
import math 

EstacionSevici = namedtuple("EstacionSevici", 
    "nombre, direccion, latitud, longitud, capacidad, puestos_libres, bicicletas_disponibles")

def selecciona_color(estacion:EstacionSevici) -> str:
    if estacion.capacidad == 0:
        return 'gray'
    disponibilidad = estacion.bicicletas_disponibles / estacion.capacidad
    if disponibilidad >= 1/3:
        if disponibilidad >= 2/3:
            return 'green'
        else:
            return 'orange'
    else:
        return 'red'

def calcula_estadisticas(estaciones: list[EstacionSevici]) -> tuple[int, int, float, int]:
    total_de_bicicletas_libres = sum(estacion.bicicletas_disponibles for estacion in estaciones)
    total_de_capacidad = sum(estacion.capacidad for estacion in estaciones)
    total_estaciones = len(estaciones)

    if total_de_capacidad > 0:
        porcentaje_ocupacion = ((total_de_capacidad - total_de_bicicletas_libres) / total_de_capacidad) *100
    else:
        porcentaje_ocupacion = 0.0

    return(total_de_bicicletas_libres, total_de_capacidad, porcentaje_ocupacion, total_estaciones)

def busca_estaciones_direccion(estaciones: list[EstacionSevici], direccion_parcial: str) -> list[EstacionSevici]:
    estaciones_con_la_direccion_necesaria = []
    for estacion in estaciones:
        if direccion_parcial.lower() in estacion.direccion.lower():
            estaciones_con_la_direccion_necesaria.append(estacion)
    return estaciones_con_la_direccion_necesaria


def busca_estaciones_con_disponibilidad(estaciones:list[EstacionSevici], min_disponibilidad: float = 0.5) -> list[EstacionSevici]:
    estaciones_con_disponibilidad = []
    for estacion in estaciones:
        if estacion.capacidad  > 0:
            disponibilidad = estacion.bicicletas_disponibles / estacion.capacidad
            if disponibilidad >= min_disponibilidad:
                estaciones_con_disponibilidad.append(estacion)
    return estaciones_con_disponibilidad


def calcula_distancia(p1: tuple[float, float], p2: tuple[float, float]) -> float:
    distancia = math.sqrt((p2[0] - p1[0])**2 + (p2[0] - p2[0])**2)
    return distancia

def busca_estacion_mas_cercana(estaciones:list[EstacionSevici], punto:tuple[float, float]) -> EstacionSevici | None:
    estacion_min = None
    distancia_min = None
    for estacion in estaciones:
        if estacion.bicicletas_disponibles > 0:
            distancia = calcula_distancia((estacion.latitud, estacion.longitud), punto)
            if distancia_min is None or distancia < distancia_min:
                estacion_min = estacion
                distancia_min = distancia
    return estacion_min


def calcula_ruta(estaciones:list[EstacionSevici], origen:tuple[float, float], destino:tuple[float, float]) -> tuple[EstacionSevici | None, EstacionSevici | None]   :
    estacion_origen = busca_estacion_mas_cercana(estaciones, origen)
    estacion_destino = busca_estacion_mas_cercana(estaciones, destino)
    return(estacion_origen, estacion_destino)