class StringDistanceService:
    """
    Servicio de dominio para calcular la distancia de Damerau-Levenshtein.
    Detecta inserciones, eliminaciones, sustituciones y transposiciones de caracteres.
    """

    @staticmethod
    def calculate_distance(s1: str, s2: str) -> int:
        s1 = s1.strip().lower()
        s2 = s2.strip().lower()

        # Inicializar matriz
        d = {}
        lenstr1 = len(s1)
        lenstr2 = len(s2)

        for i in range(-1, lenstr1 + 1):
            d[(i, -1)] = i + 1
        for j in range(-1, lenstr2 + 1):
            d[(-1, j)] = j + 1

        for i in range(lenstr1):
            for j in range(lenstr2):
                if s1[i] == s2[j]:
                    cost = 0
                else:
                    cost = 1
                d[(i, j)] = min(
                    d[(i - 1, j)] + 1,      # Borrado
                    d[(i, j - 1)] + 1,      # Inserción
                    d[(i - 1, j - 1)] + cost # Sustitución
                )
                # Transposición (Regla Damerau)
                if i > 0 and j > 0 and s1[i] == s2[j - 1] and s1[i - 1] == s2[j]:
                    d[(i, j)] = min(d[(i, j)], d[(i - 2, j - 2)] + cost)

        return d[(lenstr1 - 1, lenstr2 - 1)]
