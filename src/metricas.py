def calcular_por_90(valor, minutos):
    """Normaliza una metrica a su equivalente cada 90 minutos."""
    if minutos <= 0:
        return 0.0
    return (valor / minutos) * 90


def clasificar_tiro_xg(xg, penalti, umbral=0.30):
    """Clasifica un tiro en penalti, alta o baja calidad segun xG."""
    if penalti:
        return "penalti"
    if xg >= umbral:
        return "alta"
    return "baja"
