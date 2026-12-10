"""Genera la wiki estática de AMATHYST SMP (GitHub Pages).

Uso (desde la carpeta amathyst-wiki):  python3 _fuente/generar.py
- Copia iconos de los mods (y unos pocos de vanilla) a iconos/ y capturas a capturas/.
- Escribe index.html y una página por etapa de progreso.
Las fuentes de las imágenes están en las rutas de abajo; las capturas salen de la autoprueba de AMATHYST ITEMS
(./gradlew runClient -PitemsTest), en amathyst-items/run/screenshots/.
"""
import os
import shutil
import zipfile

AQUI = os.path.dirname(os.path.abspath(__file__))
WIKI = os.path.dirname(AQUI)
SMP = os.path.dirname(WIKI)
ITEMS = os.path.join(SMP, "amathyst-items")
TEX = os.path.join(ITEMS, "src/main/resources/assets/amathyst/textures/item")
ECO = os.path.join(SMP, "amathyst-economia/src/main/resources/assets/amathyst_economia/textures/item")
CAPS = os.path.join(ITEMS, "run/screenshots")
MC_JAR = os.path.expanduser("~/.gradle/caches/fabric-loom/1.21.1/minecraft-client.jar")
VANILLA = ["copper_ingot", "iron_ingot", "raw_iron", "raw_copper", "diamond", "netherite_ingot", "netherite_scrap", "gold_ingot",
           "coal", "lava_bucket", "dragon_breath", "amethyst_shard", "experience_bottle", "netherite_upgrade_smithing_template",
           "blaze_rod", "stone_pickaxe", "wooden_pickaxe", "iron_pickaxe", "diamond_pickaxe", "netherite_pickaxe", "diamond_chestplate",
           "netherite_chestplate", "iron_chestplate", "netherite_sword", "diamond_sword", "lapis_lazuli", "stick", "writable_book",
           "ender_eye", "golden_carrot", "blaze_powder", "echo_shard", "redstone", "book", "glowstone_dust", "ghast_tear"]

# Capturas: nombre en la wiki -> archivo de la autoprueba
CAPTURAS = {
    "vitrina": "items_1_vitrina.png", "mesa_reforzada": "items_8_mesa_reforzada.png", "yunque": "items_9_yunque.png",
    "yunque_placa": "items_21_yunque_placa.png", "joyero": "items_10_joyero.png", "horno": "items_11_horno_dragon.png",
    "horno_mundo": "items_12_horno_mundo.png", "mandoble": "items_13_mandoble_tercera.png",
    "mithril": "items_18_armadura3d_jugador_mithril.png", "adamantio": "items_17_armadura3d_jugador.png",
    "soportes": "items_15_armadura3d_frente.png", "acero": "items_22_acero.png", "estelar": "items_23_acero_estelar.png",
    "estelar_espalda": "items_24_acero_estelar_espalda.png", "infernal": "items_25_acero_infernal.png",
    "fundicion_menu": "items_28_fundicion_fundiendo.png", "fundicion_falta": "items_27_fundicion_incompleta.png",
    "fundicion": "items_31_fundicion_mundo.png", "reforzar": "items_29_yunque_reforzar.png",
    "armas": "items_32_armas_tercera.png", "armas_primera": "items_33_armas_primera.png",
    "altar_mundo": "items_34_altar_mundo.png", "altar": "items_35_altar_menu.png", "yunque_runico": "items_36_yunque_runico_menu.png",
    "grabar": "items_37_joyero_grabar.png", "pestana_runas": "items_38_pestana_runas.png",
    "pestana_armas": "items_7b_pestana_armas.png", "pestana_armaduras": "items_7c_pestana_armaduras.png",
    "pestana_minerales": "items_5_pestana_minerales.png",
    "gelida": "items_39_diamante_gelida.png", "ignea": "items_40_netherita_ignea.png", "radiante": "items_41_diamante_radiante.png",
    "radiante_espalda": "items_42_diamante_radiante_espalda.png", "arcana": "items_43_diamante_arcana.png",
    "paladin": "items_44_platino_paladin.png", "paladin_espalda": "items_45_platino_paladin_espalda.png",
    "platino_runico": "items_46_platino_runico.png", "espada_arcana": "items_47_espada_arcana_tercera.png",
    "espada_gelida": "items_48_espada_gelida_tercera.png", "espada_ignea": "items_49_espada_ignea_primera.png",
}


def preparar_imagenes():
    di, dc = os.path.join(WIKI, "iconos"), os.path.join(WIKI, "capturas")
    os.makedirs(di, exist_ok=True)
    os.makedirs(dc, exist_ok=True)
    for f in os.listdir(TEX):
        shutil.copy(os.path.join(TEX, f), di)
    for f in ["platinum_ingot.png", "raw_platinum.png", "platinum_chestplate.png", "platinum_helmet.png", "platinum_sword.png",
              "platinum_pickaxe.png"]:
        if os.path.exists(os.path.join(ECO, f)):
            shutil.copy(os.path.join(ECO, f), di)
    with zipfile.ZipFile(MC_JAR) as z:
        for v in VANILLA:
            with z.open(f"assets/minecraft/textures/item/{v}.png") as src, open(os.path.join(di, f"mc_{v}.png"), "wb") as dst:
                dst.write(src.read())
    falta = []
    for k, f in CAPTURAS.items():
        p = os.path.join(CAPS, f)
        if os.path.exists(p):
            shutil.copy(p, os.path.join(dc, k + ".png"))
        else:
            falta.append(f)
    if falta:
        print("capturas que faltan:", falta)


# ------------------------------------------------------------------ ayudas de HTML
def ic(n, cls=""):
    return f'<img class="ic {cls}" src="iconos/{n}.png" alt="">'


def chip(n, texto):
    return f'<span class="chip"><img src="iconos/{n}.png" alt="">{texto}</span>'


def foto(n, texto=""):
    cap = f"<figcaption>{texto}</figcaption>" if texto else ""
    return f'<figure><img src="capturas/{n}.png" alt="{texto}" loading="lazy">{cap}</figure>'


def tip(t, titulo="Consejo"):
    return f'<div class="tip"><b>💡 {titulo}</b>{t}</div>'


def ojo(t, titulo="Ojo"):
    return f'<div class="ojo"><b>⚠️ {titulo}</b>{t}</div>'


def ruta(pasos):
    out = []
    for i, (n, t) in enumerate(pasos):
        if i:
            out.append('<span class="fl">➜</span>')
        out.append(f'<div class="paso">{ic(n, "g")}{t}</div>')
    return '<div class="ruta">' + "".join(out) + "</div>"


PAGINAS = []   # (archivo, título corto, html)


def pagina(archivo, corto, titulo, etapa, intro, cuerpo, portada=None):
    hero = ""
    if portada:
        hero = f'<div class="hero"><img src="capturas/{portada}.png" alt=""><div class="cap"><div class="etapa">{etapa}</div><h1>{titulo}</h1></div></div>'
        cab = f'<p class="lead">{intro}</p>'
    else:
        cab = f'<div class="etapa">{etapa}</div><h1>{titulo}</h1><p class="lead">{intro}</p>'
    PAGINAS.append((archivo, corto, hero + cab + cuerpo))


# ================================================================== páginas
pagina("primeros-pasos.html", "1 · Cobre", "Primeros pasos: el cobre", "Etapa 1",
       "En AMATHYST la piedra ya no alcanza para el hierro. Tu primer objetivo es el <b>cobre</b>: es el escalón que te abre todo lo demás.",
       f"""
<h2>{ic('copper_pickaxe')} Por qué el cobre es lo primero</h2>
<p>El servidor usa una <b>progresión lenta</b>: cada mineral pide el pico del escalón anterior.</p>
<table>
<tr><th>Pico</th><th>Qué puede minar</th></tr>
<tr><td>{ic('mc_wooden_pickaxe')} Madera</td><td>Piedra y carbón</td></tr>
<tr><td>{ic('mc_stone_pickaxe')} Piedra</td><td>Cobre y carbón. <b>Ya no mina hierro.</b></td></tr>
<tr><td>{ic('copper_pickaxe')} Cobre</td><td>Hierro, lapislázuli, estaño y zinc</td></tr>
<tr><td>{ic('mc_iron_pickaxe')} Hierro</td><td>Oro, diamante, platino, cobalto y las gemas (menos el ónice)</td></tr>
<tr><td>{ic('mc_diamond_pickaxe')} Diamante</td><td>Mithril y ónice</td></tr>
<tr><td>{ic('mc_netherite_pickaxe')} Netherita</td><td>Adamantio</td></tr>
</table>

<h2>{ic('copper_chestplate')} El equipo de cobre</h2>
<p>Se hace en la <b>mesa de trabajo normal</b>, igual que el de hierro en vanilla, pero con lingotes de cobre.</p>
<div class="dos"><div>
<ul>
<li>{chip('copper_helmet','Casco')} {chip('copper_chestplate','Peto')} {chip('copper_leggings','Grebas')} {chip('copper_boots','Botas')}</li>
<li>{chip('copper_pickaxe','Pico')} {chip('copper_axe','Hacha')} {chip('copper_shovel','Pala')} {chip('copper_hoe','Azada')} {chip('copper_sword','Espada')}</li>
</ul>
<p>La armadura de cobre protege más que el cuero y menos que el hierro (12 puntos con el set completo).</p>
</div><div>
{tip("Con el pico de cobre ya puedes minar hierro. Junta bastante: lo vas a necesitar para la Mesa reforzada y para el Yunque de forja.")}
</div></div>

<h2>{ic('mc_iron_ingot')} La Mesa reforzada</h2>
<div class="dos"><div>
<p>Es la <b>segunda mesa de trabajo</b> del servidor. Casi todo lo que es de hierro para arriba se fabrica aquí, y la mesa normal no lo ve.</p>
<p><b>Cómo se hace</b> (en la mesa normal):</p>
<ul>
<li>1 mesa de trabajo en el centro</li>
<li>4 lingotes de hierro en las esquinas</li>
<li>2 lingotes de cobre a los lados</li>
<li>2 losas de piedra arriba y abajo</li>
</ul>
{tip("La Mesa reforzada <b>guarda lo que dejas en la cuadrícula</b> al cerrarla, como un cofre. Y acepta todas las recetas normales: puede reemplazar a tu mesa de trabajo.")}
</div><div>{foto('mesa_reforzada', 'La Mesa reforzada abierta.')}</div></div>
<p>Aquí se hacen, entre otras cosas: el Yunque de forja, el Martillo de forja, la Mesa de joyero, el Horno de dragón, el escudo, la ballesta y las armas de hierro.</p>
""")

pagina("forja.html", "2 · Forja", "La forja: placas y mejoras", "Etapa 2",
       "Las armaduras y herramientas buenas no salen de la mesa de trabajo: se <b>forjan</b> a martillazos sobre la pieza que ya tienes.",
       f"""
<h2>{ic('forge_hammer')} Yunque de forja y Martillo</h2>
<div class="dos"><div>
<p><b>Yunque de forja</b> (Mesa reforzada): 3 bloques de hierro arriba, 1 lingote de hierro en el medio y 3 troncos abajo.</p>
<p><b>Martillo de forja</b> (Mesa reforzada): 2 lingotes de hierro y 1 palo. Tiene usos y se gasta.</p>
<ol class="pasos">
<li>Abre el yunque y pon lo que quieres forjar.</li>
<li>Ciérralo, toma el martillo y haz <b>clic derecho</b> sobre el yunque.</li>
<li>Cada golpe llena la flecha. Al terminar, saca el resultado.</li>
</ol>
</div><div>{foto('yunque_placa', 'El yunque muestra el resultado en gris antes de forjarlo y te avisa si falta algo.')}</div></div>

<h2>{ic('iron_plate')} Las placas</h2>
<p>Las piezas desde el hierro en adelante se hacen con <b>placas</b>, no con lingotes sueltos. Una placa = <b>2 lingotes</b> en el yunque (deja vacía la casilla de la pieza).</p>
<p>{chip('iron_plate','Placa de hierro')} {chip('diamond_plate','Placa de diamante')} {chip('mithril_plate','Placa de mithril')} {chip('adamantium_plate','Placa de adamantio')} {chip('steel_plate','Placa de acero')}</p>
<table><tr><th>Pieza</th><th>Placas</th></tr>
<tr><td>Casco</td><td>3</td></tr><tr><td>Peto</td><td>4</td></tr><tr><td>Grebas</td><td>4</td></tr><tr><td>Botas</td><td>2</td></tr>
<tr><td>Pico / Hacha</td><td>2</td></tr><tr><td>Espada / Pala / Azada</td><td>1</td></tr></table>

<h2>{ic('mc_diamond_chestplate')} Mejoras en cadena</h2>
<p>Cada material se hace <b>mejorando la pieza del escalón anterior</b>. No se puede saltar: para tener un peto de diamante, antes necesitas uno de hierro.</p>
{ruta([('copper_chestplate','Cobre'),('mc_iron_chestplate','Hierro'),('mc_diamond_chestplate','Diamante'),('mithril_chestplate','Mithril')])}
<table><tr><th>Mejora</th><th>Con</th><th>Golpes</th></tr>
<tr><td>Cobre → Hierro</td><td>placas de hierro</td><td>4</td></tr>
<tr><td>Hierro → Diamante</td><td>placas de diamante</td><td>6</td></tr>
<tr><td>Diamante → Mithril</td><td>placas de mithril</td><td>8</td></tr>
<tr><td>Netherita → Adamantio</td><td>placas de adamantio + plantilla</td><td>12</td></tr></table>
{tip("La pieza mejorada <b>conserva sus encantamientos y su nombre</b>. Puedes encantar tu equipo de hierro sin miedo: no lo pierdes al subirlo.")}

<h2>Martillos mejores</h2>
<table><tr><th>Martillo</th><th>Golpes por clic</th><th>Runa máxima</th></tr>
<tr><td>{ic('forge_hammer')} de hierro</td><td>1</td><td>III</td></tr>
<tr><td>{ic('steel_forge_hammer')} de acero</td><td>2</td><td>IV</td></tr>
<tr><td>{ic('cobalt_forge_hammer')} de cobalto</td><td>2</td><td>IV</td></tr>
<tr><td>{ic('platinum_forge_hammer')} de platino</td><td>2</td><td>V</td></tr>
<tr><td>{ic('star_steel_forge_hammer')} de acero estelar</td><td>3</td><td>VI</td></tr></table>
<p>La «runa máxima» importa más adelante, en la <a href="runas.html">etapa de las runas</a>.</p>
""", portada="yunque")

pagina("gemas.html", "3 · Gemas", "Gemas y la Mesa de joyero", "Etapa 3",
       "Cada gema nace en una región distinta del mundo. Viajar (o comerciar) es parte del juego.",
       f"""
<h2>{ic('ruby')} Dónde está cada gema</h2>
<table><tr><th>Gema</th><th>Dónde</th><th>Altura</th><th>Pico</th></tr>
<tr><td>{ic('ruby')} Rubí</td><td>Desiertos, badlands y sabanas</td><td>Y −16 a 64</td><td>hierro</td></tr>
<tr><td>{ic('sapphire')} Zafiro</td><td>Biomas fríos, montañas nevadas y océanos fríos</td><td>Y −32 a 48</td><td>hierro</td></tr>
<tr><td>{ic('topaz')} Topacio</td><td>Junglas, bosques floridos y llanuras</td><td>Y −16 a 64</td><td>hierro</td></tr>
<tr><td>{ic('peridot')} Peridoto</td><td>Pantanos, bosques oscuros y cuevas frondosas</td><td>Y −32 a 32</td><td>hierro</td></tr>
<tr><td>{ic('onyx')} Ónice</td><td>Cualquier bioma, <b>sólo en pizarra profunda</b></td><td>Y −64 a −24</td><td>diamante</td></tr>
<tr><td>{ic('amber')} Ámbar</td><td colspan="3">No se mina: se consigue comerciando.</td></tr>
<tr><td>{ic('amathyst_crystal')} Cristal de Amathyst</td><td colspan="3">La gema del servidor. <b>Sólo como recompensa.</b></td></tr>
</table>
{tip("Fortuna funciona con las menas de gemas. Toque de seda te da la mena entera.")}

<h2>{ic('jeweler_chisel')} Tallar en la Mesa de joyero</h2>
<div class="dos"><div>
<p>Al minar sacas la <b>gema en bruto</b> {ic('raw_ruby')}. Para usarla hay que <b>tallarla</b> {ic('ruby')} en la Mesa de joyero.</p>
<p><b>Mesa de joyero</b> (Mesa reforzada): 3 tablones de madera oscura arriba, 1 bloque de amatista y 1 vidrio en el medio, 2 lingotes de oro y 1 de cobre abajo.</p>
<table><tr><th></th><th>Sale bien</th><th>2 fragmentos</th><th>Se rompe</th></tr>
<tr><td>Sin cincel</td><td>70 %</td><td>20 %</td><td>10 %</td></tr>
<tr><td>{ic('jeweler_chisel')} Con cincel</td><td>85 %</td><td>10 %</td><td>5 %</td></tr>
<tr><td>{ic('cobalt_jeweler_chisel')} Cincel de cobalto</td><td>92 %</td><td></td><td></td></tr></table>
<p>{ic('ruby_fragment')} <b>4 fragmentos</b> vuelven a ser 1 gema en bruto: nada se pierde del todo.</p>
</div><div>{foto('joyero', 'La Mesa de joyero, pestaña Tallar.')}</div></div>

<h2>¿Para qué sirven?</h2>
<ul>
<li><b>Engastar</b> una gema en tu arma o armadura para darle un extra permanente → <a href="engaste.html">Engaste</a>.</li>
<li><b>Grabar runas</b>: la gema decide la familia de la runa → <a href="runas.html">Runas</a>.</li>
<li><b>Comerciar</b>: cada región tiene la suya, así que valen en la casa de subastas.</li>
</ul>
""")

pagina("nether.html", "4 · Nether", "Al Nether: Horno de dragón, platino y mithril", "Etapa 4",
       "Los metales nobles no se funden en un horno común. Para eso necesitas el <b>Horno de dragón</b>, y para hacerlo, una visita al Nether.",
       f"""
<h2>🐉 El Horno de dragón</h2>
<div class="dos"><div>
<p>Es un horno grande (2×2×2) con forma de cabeza de dragón. Se coloca como un solo bloque.</p>
<p><b>Cómo se hace</b> (Mesa reforzada): 4 ladrillos de piedra negra pulida, 2 bloques de hierro, 1 alto horno, 1 vara de blaze {ic('mc_blaze_rod')} y 1 bloque de magma.</p>
<ul>
<li>Funde el <b>platino</b> y el <b>mithril</b> (20 s por lingote).</li>
<li>Combustible: carbón, bloque de carbón, lava o vara de blaze.</li>
<li>En la casilla de <b>catalizador</b> va el aliento de dragón {ic('mc_dragon_breath')}: 80 s de fuego de dragón, <b>doble velocidad</b>, y es obligatorio para el adamantio.</li>
</ul>
</div><div>{foto('horno_mundo', 'El Horno de dragón en el mundo.')}{foto('horno', 'Su menú: entrada, combustible, catalizador y salida.')}</div></div>

<h2>{ic('platinum_ingot')} Platino</h2>
<p>Sale bajo tierra en todo el Mundo Normal (Y −64 a 16), con pico de hierro. Su equipo (del mod de Economía) está entre el hierro y el diamante, pero es <b>el más encantable de todos</b> (24).</p>
<p>{chip('raw_platinum','Platino en bruto')} ➜ Horno de dragón ➜ {chip('platinum_ingot','Lingote de platino')}</p>
<p>Puesta, la armadura de platino se ve como una <b>armadura de paladín</b> en 3D:</p>
<div class="dos">{foto('paladin', 'Armadura de platino «Paladín».')}{foto('paladin_espalda', 'Por detrás: capa y tabardo azules.')}</div>

<h2>{ic('mithril_ingot')} Mithril</h2>
<p>La mena de mithril está <b>sólo en pizarra profunda</b>, muy abajo (Y −64 a −20), y es rara. Pide pico de diamante.</p>
<p>{chip('raw_mithril','Mithril en bruto')} ➜ Horno de dragón ➜ {chip('mithril_ingot','Lingote de mithril')} ➜ Yunque ➜ {chip('mithril_plate','Placa de mithril')}</p>
<div class="dos"><div>
<p>El <b>set de mithril</b> se forja sobre el de diamante (8 golpes). Es ligero y muy encantable. Con el set completo: <b>+10 % de velocidad</b> y sin daño por caída hasta 6 bloques.</p>
</div><div>{foto('mithril', 'Armadura de mithril en 3D.')}</div></div>
""", portada="horno_mundo")

pagina("aleaciones.html", "5 · Aleaciones", "Aleaciones: la Fundición", "Etapa 5",
       "Mezclando metales en la <b>Fundición</b> consigues bronce, acero, acero estelar y acero infernal.",
       f"""
<h2>{ic('tin_ingot')} Minerales nuevos</h2>
<table><tr><th>Mineral</th><th>Altura</th><th>Pico</th></tr>
<tr><td>{ic('raw_tin')} Estaño</td><td>Y −16 a 112</td><td>cobre</td></tr>
<tr><td>{ic('raw_zinc')} Zinc</td><td>Y −24 a 64</td><td>cobre</td></tr>
<tr><td>{ic('raw_cobalt')} Cobalto</td><td>Y −64 a 16 (más escaso)</td><td>hierro</td></tr></table>
<p>Los tres se funden en un horno o alto horno normal.</p>

<h2>🔥 Construir la Fundición</h2>
<div class="dos"><div>
<p>El <b>Crisol de aleaciones</b> es el frente de una torre. Necesitas:</p>
<ul>
<li>Una torre de <b>ladrillo refractario de cobalto</b> de 3×3×4 detrás y alrededor del crisol.</li>
<li><b>Lava cayendo</b> por la columna del centro (una fuente arriba de todo basta).</li>
<li>Losas de ladrillo refractario en las 4 esquinas de arriba y barrotes de hierro sobre el crisol.</li>
<li>A cada lado: una <b>boquilla refractaria</b>, dos <b>tubos de cristal refractario</b> y, debajo del último, un <b>Crisol de carga</b>.</li>
</ul>
{tip("No te preocupes por memorizarlo: si algo falta, el menú del crisol te dice qué es (por ejemplo «Falta: Tubo de cristal refractario ×2») y marca el lugar con chispas rojas.")}
</div><div>{foto('fundicion', 'Una fundición completa.')}{foto('fundicion_falta', 'El menú avisa qué falta.')}</div></div>

<h2>{ic('steel_ingot')} Recetas</h2>
<table><tr><th>Metales</th><th>Resultado</th><th>Tiempo</th></tr>
<tr><td>{ic('mc_copper_ingot')} cobre + {ic('zinc_ingot')} zinc o {ic('tin_ingot')} estaño</td><td>{ic('bronze_ingot')} 2 de bronce</td><td>10 s</td></tr>
<tr><td>{ic('mc_iron_ingot')} hierro + {ic('mc_coal')} carbón</td><td>{ic('steel_ingot')} acero</td><td>10 s</td></tr>
<tr><td>{ic('steel_ingot')} acero + {ic('mithril_ingot')} mithril</td><td>{ic('star_steel_ingot')} acero estelar</td><td>15 s</td></tr>
<tr><td>{ic('steel_ingot')} acero + {ic('adamantium_ingot')} adamantio</td><td>{ic('infernal_steel_ingot')} acero infernal</td><td>20 s</td></tr></table>
{foto('fundicion_menu', 'Cargando los dos metales y fundiendo.')}

<h2>Los sets de aleación</h2>
<p>Se forjan en el Yunque de forja con placas de la aleación, sobre la pieza de abajo:</p>
<table><tr><th>Set</th><th>Sobre</th><th>Golpes</th><th>Nivel</th></tr>
<tr><td>{ic('bronze_chestplate')} Bronce</td><td>cobre</td><td>4</td><td>entre cobre y hierro</td></tr>
<tr><td>{ic('steel_chestplate')} Acero</td><td>hierro</td><td>6</td><td>entre hierro y diamante</td></tr>
<tr><td>{ic('star_steel_chestplate')} Acero estelar</td><td>acero</td><td>10</td><td>sobre el mithril, muy encantable</td></tr>
<tr><td>{ic('infernal_steel_chestplate')} Acero infernal</td><td>acero</td><td>14</td><td>sobre el adamantio, no se quema</td></tr></table>
<div class="tres">{foto('acero','Acero')}{foto('estelar','Acero estelar')}{foto('infernal','Acero infernal')}</div>
""", portada="fundicion")

pagina("endgame.html", "6 · Netherita y adamantio", "Netherita y adamantio", "Etapa 6",
       "La cima del equipo forjado. El adamantio está por encima de la netherita y sale del Nether profundo.",
       f"""
<h2>{ic('adamantium_ingot')} Adamantio</h2>
<div class="dos"><div>
<ul>
<li>La <b>mena antigua de adamantio</b> está en los <b>deltas de basalto</b> y los <b>valles de almas</b> del Nether (Y 8 a 40), escondida como los restos ancestrales.</li>
<li>Pide pico de <b>netherita</b>.</li>
<li>Se funde a {ic('adamantium_scrap')} restos; <b>4 restos + 4 lingotes de oro</b> = 1 lingote. En el Horno de dragón, con aliento de dragón.</li>
</ul>
<h3>{ic('adamantium_upgrade_template')} La plantilla</h3>
<p>La <b>Plantilla de forja de adamantio</b> no se fabrica: está en cofres de <b>bastiones</b> (30 % en el tesoro) y <b>fortalezas del Nether</b>. Se duplica con 7 diamantes y basalto.</p>
<h3>Forjarlo</h3>
<p>Pieza de <b>netherita</b> + placas de adamantio + plantilla, en el Yunque de forja (12 golpes).</p>
<p>Set completo: <b>+2 ❤</b> a cambio de −10 % de velocidad. No se quema.</p>
</div><div>{foto('adamantio', 'Armadura de adamantio en 3D, con cuernos.')}</div></div>

<h2>{ic('mithril_chestplate')} ¿Y si vengo del mithril?</h2>
<p>Puedes <b>reforzar</b> tu pieza de mithril con netherita y luego subirla a adamantio:</p>
{ruta([('mithril_chestplate','Mithril'),('mc_netherite_ingot','+ netherita + plantilla'),('mithril_chestplate','Mithril reforzado'),('adamantium_chestplate','Adamantio')])}
<p>La pieza reforzada ya no se quema y gana +1 de dureza (armadura) o +1 de daño (armas).</p>
{foto('reforzar', 'Reforzando un peto de mithril en el yunque.')}
""", portada="adamantio")

pagina("runas.html", "7 · Runas", "Runas: la maestría rúnica", "Etapa 7",
       "Las runas son mejoras <b>caras</b> que se impregnan en tu equipo. Una runa sola rinde poco; una runa de tier alto, junto a tus encantamientos, te lleva más allá del máximo de vanilla.",
       f"""
{ruta([('rune_blank','Piedra en blanco'),('rune_ignea','Grabar (Mesa de joyero)'),('rune_radiante','Subir de tier (Altar)'),('mc_diamond_sword','Impregnar (Yunque rúnico)')])}

<h2>{ic('rune_blank')} 1. Crear la runa</h2>
<div class="dos"><div>
<ul>
<li>{ic('rune_dust')} <b>Polvo rúnico</b>: 2 fragmentos de amatista + 1 fragmento de gema + 1 lapislázuli = 2 polvos.</li>
<li>{ic('rune_blank')} <b>Piedra rúnica en blanco</b> (Mesa reforzada): polvo rúnico, amatista y pizarra profunda pulida.</li>
<li>En la <b>Mesa de joyero</b>, pestaña <b>Grabar</b>: piedra en blanco + <b>gema</b> (decide la familia) + <b>partes mágicas</b> (deciden la runa) → runa de tier I. Cuesta 5 niveles.</li>
</ul>
{ojo("Sin cincel, la piedra se raja el 15 % de las veces (la gema y las partes no se pierden).")}
</div><div>{foto('grabar', 'La pestaña Grabar de la Mesa de joyero.')}</div></div>

<h2>Las 7 familias</h2>
<table><tr><th>Familia</th><th>Gema</th><th>Ejemplos</th></tr>
<tr><td>{ic('rune_ignea')} Ígnea</td><td>{ic('ruby')} Rubí</td><td>Filo ardiente, Fundición, Corazón de brasa</td></tr>
<tr><td>{ic('rune_radiante')} Radiante</td><td>{ic('topaz')} Topacio</td><td>Castigo solar, Halo, Visión clara</td></tr>
<tr><td>{ic('rune_vital')} Vital</td><td>{ic('peridot')} Peridoto</td><td>Cosecha, Vigor, Renuevo</td></tr>
<tr><td>{ic('rune_gelida')} Gélida</td><td>{ic('sapphire')} Zafiro</td><td>Escarcha, Temple, Paso helado</td></tr>
<tr><td>{ic('rune_umbria')} Umbría</td><td>{ic('onyx')} Ónice</td><td>Sangría, Velo, Despojo</td></tr>
<tr><td>{ic('rune_telurica')} Telúrica</td><td>{ic('amber')} Ámbar</td><td>Maestría minera, Veta, Raíz</td></tr>
<tr><td>{ic('rune_arcana')} Arcana</td><td>{ic('mc_amethyst_shard')} Amatista</td><td>Sabiduría, Desgarro arcano, Égida</td></tr></table>
<p>En un mismo objeto sólo conviven runas de la <b>misma familia o de familias vecinas</b> (la ígnea va con la radiante, pero no con la gélida). La <b>arcana va con todas</b>, pero sólo una por objeto.</p>
{tip("En el juego, pasa el mouse sobre una runa o un objeto con runas y mantén <b>Shift</b>: verás qué hace exactamente cada una.")}

<h2>{ic('rune_tier_6')} 2. Subir de tier en el Altar rúnico</h2>
<div class="dos"><div>
<p>Las runas van del <b>tier I al VI</b>. El altar sube un tier por ritual, a cambio de <b>niveles de experiencia</b>: cuantos más niveles sacrificas, más probabilidad.</p>
<ul>
<li>Rodea el altar de <b>pilares de amatista</b> (4 bloques de amatista + 1 pizarra profunda tallada): de 2 a 8 según el tier. Cada pilar de más suma +2 %.</li>
<li>El ritual dura 10 s. Si te alejas o te pegan, se corta y pierdes la mitad de los niveles.</li>
<li>Si falla, la runa puede quedar igual, <b>bajar</b> un tier o, desde el IV, <b>romperse</b>.</li>
</ul>
{tip("Un 5 % de los éxitos son críticos y suben <b>dos</b> tiers.")}
</div><div>{foto('altar_mundo', 'El Altar rúnico con sus pilares.')}{foto('altar', 'Elige los niveles: la probabilidad se ve antes de empezar.')}</div></div>

<h2>{ic('star_steel_forge_hammer')} 3. Impregnar en el Yunque rúnico</h2>
<div class="dos"><div>
<p>Pon el objeto y la runa, y golpea con un martillo (2 golpes por tier). El <b>riesgo</b> depende del tier y del martillo: uno mejor arriesga menos y llega a tiers más altos.</p>
{ojo("Si sale mal: la mitad de las veces se pierde la runa y la otra mitad <b>se rompe el objeto</b>. Una runa puesta no se quita: sólo se reemplaza por otra.")}
</div><div>{foto('yunque_runico', 'El Yunque rúnico te dice el riesgo con el martillo que tienes en la mano.')}</div></div>

<h2>Límites por material</h2>
<p>Cada pieza admite un máximo de encantamientos y de runas. El tooltip te los muestra («Encantamientos x/y · Runas x/y»).</p>
<table><tr><th>Material</th><th>Encantamientos</th><th>Runas</th></tr>
<tr><td>Madera, cuero</td><td>1</td><td>0</td></tr><tr><td>Piedra, cota de malla</td><td>2</td><td>0</td></tr>
<tr><td>Cobre</td><td>2</td><td>1</td></tr><tr><td>Hierro, bronce</td><td>3</td><td>1</td></tr><tr><td>Acero</td><td>3</td><td>2</td></tr>
<tr><td>Oro</td><td>5</td><td>2</td></tr><tr><td>Diamante</td><td>4</td><td>2</td></tr><tr><td>Mithril</td><td>5</td><td>2 (3 reforzado)</td></tr>
<tr><td>Platino</td><td>4</td><td>3</td></tr><tr><td>Acero estelar</td><td>5</td><td>3</td></tr><tr><td>Netherita</td><td>4</td><td>3</td></tr>
<tr><td>Acero infernal</td><td>3</td><td>4</td></tr><tr><td>Adamantio</td><td>4</td><td>4</td></tr></table>
""", portada="altar_mundo")

pagina("engaste.html", "8 · Engaste y despertar", "Engaste y formas despertadas", "Etapa 8",
       "Lo último: ponle una gema a tu equipo y, si tiene una runa de tier V o más, despiértalo.",
       f"""
<h2>{ic('gem_setting_template')} Engastar una gema</h2>
<p>Necesitas la <b>Plantilla de engaste</b>. No se fabrica: aparece en cofres de mazmorras, templos, fortalezas, ciudades antiguas y mansiones. <b>No se gasta al usarla</b>.</p>
<p>En la <b>mesa de herrería</b>: plantilla + arma o armadura + gema tallada. Cada objeto lleva <b>una sola gema</b>; si pones otra, la anterior se pierde.</p>
<table><tr><th>Gema</th><th>En un arma</th><th>En una armadura</th></tr>
<tr><td>{ic('ruby')} Rubí</td><td>+1 de daño</td><td>+1 ❤ de vida máxima</td></tr>
<tr><td>{ic('sapphire')} Zafiro</td><td>+10 % de velocidad de ataque</td><td>+1 de armadura</td></tr>
<tr><td>{ic('topaz')} Topacio</td><td>+1 nivel de Botín</td><td>+1 de suerte</td></tr>
<tr><td>{ic('peridot')} Peridoto</td><td>Cura 1 ❤ al matar</td><td>Regeneración 3 s al recibir daño (cada 20 s)</td></tr>
<tr><td>{ic('onyx')} Ónice</td><td>+3 de daño a no-muertos</td><td>+5 % de resistencia al empuje</td></tr>
<tr><td>{ic('amber')} Ámbar</td><td>+0,5 de alcance</td><td>+5 % de velocidad de minado</td></tr>
<tr><td>{ic('amathyst_crystal')} Cristal de Amathyst</td><td>+2 de daño, y brilla</td><td>+2 de dureza, y brilla</td></tr></table>

<h2>✦ Formas despertadas</h2>
<p>Una pieza de <b>diamante o netherita</b> (o la <b>espada de netherita</b>) con una runa <b>tier V o VI</b> de la familia <b>ígnea, gélida, radiante o arcana</b> despierta: cambia a una armadura 3D de su familia y gana un efecto extra.</p>
<div class="dos">{foto('gelida', 'Diamante gélido.')}{foto('ignea', 'Netherita ígnea.')}</div>
<div class="dos">{foto('radiante', 'Diamante radiante.')}{foto('arcana', 'Diamante arcano.')}</div>
<table><tr><th>Familia</th><th>Por cada pieza</th><th>Con las 4 piezas</th></tr>
<tr><td>{ic('rune_ignea')} Ígnea</td><td>10 % de prender fuego a quien te pega</td><td>Resistencia al fuego mientras ardes</td></tr>
<tr><td>{ic('rune_gelida')} Gélida</td><td>10 % de ralentizar a quien te pega</td><td>No te congelas y caminas sobre nieve polvo</td></tr>
<tr><td>{ic('rune_radiante')} Radiante</td><td>10 % de debilitar y marcar a quien te pega</td><td>Regeneración bajo el sol</td></tr>
<tr><td>{ic('rune_arcana')} Arcana</td><td>−5 % de daño mágico</td><td>Inmune al veneno y al marchitamiento</td></tr></table>

<h3>{ic('mc_netherite_sword')} La espada despertada</h3>
<div class="dos"><div>
<table><tr><th>Familia</th><th>Efecto</th></tr>
<tr><td>Gélida</td><td>20 % de Lentitud II por 3 s</td></tr>
<tr><td>Ígnea</td><td>Aspecto ígneo I gratis; los críticos prenden fuego alrededor</td></tr>
<tr><td>Radiante</td><td>+3 de daño a no-muertos; cura 1 ❤ al matar</td></tr>
<tr><td>Arcana</td><td>15 % de +4 de daño mágico que ignora la armadura</td></tr></table>
</div><div>{foto('espada_arcana', 'Espada de netherita arcana.')}</div></div>
<div class="dos">{foto('espada_gelida', 'Espada gélida.')}{foto('espada_ignea', 'Espada ígnea en primera persona.')}</div>

<h2>{ic('runic_platinum_chestplate')} Platino rúnico</h2>
<div class="dos"><div>
<p>La alternativa «de paladín» a la netherita. En la <b>mesa de herrería</b>:</p>
<p>{chip('mc_netherite_upgrade_smithing_template','Plantilla de netherita')} + {chip('platinum_chestplate','pieza de platino con runa ígnea V o VI')} + {chip('mc_netherite_ingot','lingote de netherita')}</p>
<p>Sale la pieza de <b>platino rúnico</b>: estadísticas de netherita, no se quema, la encantabilidad del platino y siempre tiene la forma ígnea despertada.</p>
</div><div>{foto('platino_runico', 'Armadura de platino rúnico: oro, tela roja y corona de llamas.')}</div></div>
""", portada="gelida")


pagina("armas.html", "Armas", "Armas: 8 clases para cada estilo", "Extra",
       "Además de espadas y mandobles, hay <b>8 clases de arma</b> en 13 materiales. Cada una pega distinto.",
       f"""
<div class="dos">{foto('armas', 'Alabarda de acero estelar y daga de oro.')}{foto('mandoble', 'Mandoble de adamantio.')}</div>
<table><tr><th>Clase</th><th>Qué tiene de especial</th></tr>
<tr><td>{ic('iron_dagger')} Daga</td><td>Rápida. En la mano secundaria te da velocidad.</td></tr>
<tr><td>{ic('iron_sabre')} Sable</td><td>Barre más fuerte a los de al lado.</td></tr>
<tr><td>{ic('iron_rapier')} Estoque</td><td>Críticos ×1,75.</td></tr>
<tr><td>{ic('iron_spear')} Lanza</td><td>Más alcance.</td></tr>
<tr><td>{ic('iron_halberd')} Alabarda</td><td>Alcance y <b>rompe escudos</b>.</td></tr>
<tr><td>{ic('iron_war_axe')} Hacha de guerra</td><td>Pega fuerte y <b>rompe escudos</b>.</td></tr>
<tr><td>{ic('iron_warhammer')} Martillo de guerra</td><td>Empuja más.</td></tr>
<tr><td>{ic('iron_mace')} Maza</td><td>+50 % de daño a quien lleva armadura.</td></tr>
<tr><td>{ic('iron_greatsword')} Mandoble</td><td>Espada +2 de daño, más lenta (1,0), y se ve más grande.</td></tr></table>
<p>Se hacen como las herramientas: madera, piedra y cobre en la mesa normal; oro en la Mesa reforzada; el resto mejorando en el Yunque de forja.</p>
{foto('pestana_armas', 'Todas las armas, en la pestaña AMATHYST · Armas del modo creativo.')}
""")

# ------------------------------------------------------------------ portada
ETAPAS = [
    ("primeros-pasos.html", "copper_pickaxe", "Primeros pasos", "Cobre, el nuevo primer escalón, y la Mesa reforzada."),
    ("forja.html", "forge_hammer", "La forja", "Yunque, martillo, placas y mejoras en cadena."),
    ("gemas.html", "ruby", "Gemas", "Dónde está cada gema y cómo tallarla."),
    ("nether.html", "mithril_ingot", "Horno de dragón", "Platino y mithril: los metales nobles."),
    ("aleaciones.html", "steel_ingot", "Aleaciones", "La Fundición: bronce, acero y acero estelar."),
    ("endgame.html", "adamantium_ingot", "Netherita y adamantio", "La cima del equipo forjado."),
    ("runas.html", "rune_arcana", "Runas", "Grabar, subir de tier e impregnar."),
    ("engaste.html", "gem_setting_template", "Engaste y despertar", "Gemas en tu equipo y armaduras despertadas."),
    ("armas.html", "iron_halberd", "Armas", "8 clases de arma, cada una con su estilo."),
]
cards = "".join(f'<a class="card" href="{a}"><h3><span class="num">{i + 1 if a != "armas.html" else "★"}</span>{ic(n, "g")}{t}</h3><p>{d}</p></a>'
                for i, (a, n, t, d) in enumerate(ETAPAS))
INICIO = f"""
<div class="hero"><img src="capturas/paladin.png" alt=""><div class="cap"><div class="etapa">Guía del jugador</div><h1>Bienvenido a AMATHYST SMP</h1></div></div>
<p class="lead">Un servidor de supervivencia donde <b>progresar cuesta</b> y por eso vale la pena. Esta wiki te lleva paso a paso, del primer pico de cobre hasta las armaduras despertadas.</p>

<h2>{ic('mc_iron_pickaxe')} La ruta del progreso</h2>
{ruta([('copper_pickaxe','Cobre'),('bronze_ingot','Bronce'),('mc_iron_ingot','Hierro'),('platinum_ingot','Platino'),('steel_ingot','Acero'),
       ('mc_diamond','Diamante'),('mithril_ingot','Mithril'),('star_steel_ingot','Acero estelar'),('mc_netherite_ingot','Netherita'),
       ('adamantium_ingot','Adamantio'),('infernal_steel_ingot','Acero infernal')])}
<p>Y por encima de todo eso, las <b>runas</b>, el <b>engaste</b> y las <b>formas despertadas</b>.</p>

<h2>Por dónde empezar</h2>
<div class="cards">{cards}</div>

<h2>{ic('mc_book')} Tres cosas que tienes que saber</h2>
<div class="tres">
<div class="card"><h3>⛏️ La piedra no mina hierro</h3><p>Necesitas un pico de cobre. Cada mineral pide el pico del escalón anterior.</p></div>
<div class="card"><h3>🔨 Se forja, no se fabrica</h3><p>Hierro, diamante y lo que viene después se hacen en el Yunque de forja, mejorando la pieza que ya tienes.</p></div>
<div class="card"><h3>✨ Nada se pierde</h3><p>Al mejorar una pieza conservas sus encantamientos y su nombre.</p></div>
</div>
{foto('vitrina', 'Algunas de las cosas que vas a ir consiguiendo.')}
"""


def plantilla(archivo, titulo, cuerpo):
    menu = "".join(f'<a href="{a}"{" class=act" if a == archivo else ""}>{c}</a>' for a, c, _ in PAGINAS)
    idx = [a for a, _, _ in PAGINAS]
    sig = ""
    if archivo in idx:
        i = idx.index(archivo)
        ant = f'<a href="{PAGINAS[i - 1][0]}"><small>← Anterior</small>{PAGINAS[i - 1][1]}</a>' if i > 0 else '<a href="index.html"><small>←</small>Inicio</a>'
        nxt = f'<a href="{PAGINAS[i + 1][0]}"><small>Siguiente →</small>{PAGINAS[i + 1][1]}</a>' if i + 1 < len(PAGINAS) else "<span></span>"
        sig = f'<div class="sig">{ant}{nxt}</div>'
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · AMATHYST WIKI</title><link rel="icon" href="iconos/amathyst_crystal.png"><link rel="stylesheet" href="estilo.css"></head>
<body><header class="top"><div class="in"><a class="logo" href="index.html">{ic('amathyst_crystal')}<span>AMATHYST WIKI</span></a>
<nav class="menu">{menu}</nav></div></header>
<main>{cuerpo}{sig}</main>
<footer>AMATHYST WIKI · guía para jugadores de AMATHYST SMP · Minecraft 1.21.1. No es un sitio oficial de Minecraft ni de Mojang.</footer>
</body></html>
"""


def limpiar():
    """Borra las imágenes que ninguna página usa (GitHub sube de a 100 archivos por la web)."""
    import glob
    import re
    usadas = set()
    for f in glob.glob(os.path.join(WIKI, "*.html")):
        usadas |= set(re.findall(r'(?:src|href)="((?:iconos|capturas)/[^"]+)"', open(f, encoding="utf-8").read()))
    for p in glob.glob(os.path.join(WIKI, "*/*.png")):
        if os.path.relpath(p, WIKI) not in usadas:
            os.remove(p)


if __name__ == "__main__":
    preparar_imagenes()
    shutil.copy(os.path.join(AQUI, "estilo.css"), os.path.join(WIKI, "estilo.css"))
    with open(os.path.join(WIKI, "index.html"), "w", encoding="utf-8") as f:
        f.write(plantilla("index.html", "Inicio", INICIO))
    for a, c, html in PAGINAS:
        with open(os.path.join(WIKI, a), "w", encoding="utf-8") as f:
            f.write(plantilla(a, c, html))
    open(os.path.join(WIKI, ".nojekyll"), "w").close()
    limpiar()
    print(len(PAGINAS) + 1, "páginas")
