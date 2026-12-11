
# Fotos por rubro (archivo, ancho, alto, texto)
_T = {f: (f, w, h, t) for f, w, h, t in C.TRABAJOS}
def _v(f, t): return (f, 300, 400, t)
def _h(f, t): return (f, 400, 300, t)
GALERIAS = {
    "pintor-de-casas-escobar": [_T["salon-pintado"], _T["interior-1"], _T["frente-1"], _T["fachada"],
        _v("pasillo-pintado", "Pasillo pintado, con luces nuevas"), _h("pileta-pintada", "Pileta pintada")],
    "albanil-escobar": [_T["pileta-noche"], _T["frente-despues"],
        _v("apertura-pared", "Apertura de pared para ampliar un ambiente")],
    "plomero-escobar": [_h("canerias-contrapiso", "Cañerías nuevas antes del contrapiso"),
        _v("bano-obra", "Baño en remodelación")],
    "colocacion-de-pisos-escobar": [_v("hall-piso", "Hall con piso nuevo"), _h("galeria-piso", "Galería con piso cerámico"),
        _v("zocalo-piso", "Piso y zócalo terminados")],
    "impermeabilizacion-de-techos-escobar": [_v("cielorraso-machimbre", "Cielorraso de madera machimbrada")],
    "herrero-escobar": [_v("pergola-2", "Estructura de pérgola")],
    "electricista-escobar": [_v("pileta-luces", "Luces de pileta instaladas"),
        _v("canaleta-cables", "Canaleta para pasar cables nuevos")],
}
