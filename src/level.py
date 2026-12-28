# Map locig
# EESMÄRK:
# Salvestada koopakaart 2D-loendina.
#
# RUUDUSTIKU TÜÜBID:
# 0 = Põrand (kõndimiseks lubatud)
# 1 = Sein (läbimatu)
#
# KUIDAS KAART TÖÖTAB:
# - Iga sisemine loend tähistab ühte rida.
# - Iga number tähistab ühte ruutu.
# - Esimene indeks = rida.
# - Teine indeks = veerg.
# - Pythoni indeksite lugemine algab nullist (0).
#
# PRAEGUNE KAART:
# 6 rida x 8 veergu
# Ruudu suurus: 32 x 32 pikslit
# Kaardi suurus: 256 x 192 pikslit
# ÜLESANDED:
# [ ] Loo koopakaart.
# [ ] Kontrolli, et kõik read oleksid sama pikkusega.
# [ ] Loo koopa ümber seinad.
# [ ] Lisa koridorid ja ruumid.
# [ ] Kontrolli kaardi mõõtmeid.
#
# JÄRGMINE ETAPP:
# Pane Pygame lugema kaarti ning joonistama
# ekraanile seinu ja põrandaid.
#
# ========================================== 


DUNGEON_MAP = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 0, 1, 1, 0, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1]
]
MAP_ROWS = len(DUNGEON_MAP)
MAP_COLUMNS = len(DUNGEON_MAP[0])
