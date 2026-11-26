"""Genera mundomovil/site/{admin,index}.html a partir de la versión publicada de AMINK TECH (../site).
Uso: python -I build_mm.py"""
import base64, re, pathlib

MM = pathlib.Path(__file__).parent
AMK = MM.parent
URL, KEY = 'https://zwhoneeqnqpfdzmerbat.supabase.co', 'sb_publishable_QRP8s56oWJpDErnR20qOWw_sF547GyK'
MAIL = 'mundomovilcase@gmail.com'


def rep(t, old, new, expect=None):
    n = t.count(old)
    if n == 0 or (expect is not None and n != expect):
        raise SystemExit(f'texto {old[:70]!r}: {n} coincidencias (esperadas {expect or ">0"})')
    return t.replace(old, new)


b64 = lambda p: base64.b64encode(p.read_bytes()).decode()
LOGOS = [(b64(AMK / 'brand' / n), b64(MM / 'brand' / n)) for n in ('mark256.png', 'mark128.png', 'wordmark.png', 'wordmark-light.png')]

COLORS = [  # AMINK (azul marino) -> Mundo Móvil (negro, rojo y plata del logo)
    ('#0D1B2A', '#0A0A0A'), ('#1B3A5C', '#2A2A2A'), ('#2563EB', '#E10600'), ('#3B82F6', '#FF2A1A'),
    ('#93C5FD', '#FCA5A5'), ('#DBEAFE', '#FEE2E2'), ('#EFF6FF', '#FEF2F2'),
    ('#132B55', '#3A0A08'), ('#0E1C36', '#1A0605'), ('#1E4FB8', '#B80500'), ('#131F35', '#1C1C1C'), ('#0E1726', '#111111'),
    ('#1D4ED8', '#C10500'), ('#2F6FED', '#F0281A'), ('#1E3A8A', '#7F0A05'), ('#16294A', '#2B1210'), ('#22355A', '#3A2522'),
    ('#253247', '#2F2F2F'), ('#0B1422', '#0B0B0B'), ('#EEF3FA', '#F5F3F3'), ('#EFF4FB', '#F6F4F4'), ('#E8EFFA', '#F1EDED'),
    ('37,99,235', '225,6,0'), ('59,130,246', '255,42,26'), ('29,78,216', '193,5,0'), ('13,27,42', '10,10,10'), ('6,14,26', '5,5,5'),
]


def marca(t):
    for a, b in COLORS:
        t = re.sub(re.escape(a), b, t, flags=re.I)
    for a, b in LOGOS:
        t = t.replace(a, b)
    t = t.replace('https://qgnmoeyrbicdwjxnbfwd.supabase.co', URL).replace('sb_publishable_MbpKNUbFKioTq8LBX77kPw_-S-vGK-L', KEY)
    t = t.replace('aminktechcelulares@gmail.com', MAIL)
    t = t.replace('AMINK TECH TECNOLOGY', 'MUNDO MÓVIL').replace('AMINK TECH Tecnology', 'Mundo Móvil Soluciones Tecnológicas')
    t = t.replace('AMINK TECH', 'Mundo Móvil').replace('Tu mundo en buenas manos', 'Soluciones Tecnológicas')
    return t


# ------------------------------------------------------------------ admin.html
a = marca((AMK / 'site/admin.html').read_text(encoding='utf-8'))
a = rep(a, '<div class="brand-sub" id="bizSub">Tecnology</div>', '<div class="brand-sub" id="bizSub">Soluciones Tecnológicas</div>', expect=1)
a = rep(a, "prefijoSKU: 'AT'", "prefijoSKU: 'MM'", expect=1)
a = rep(a, "c.prefijoSKU = 'AT';", "c.prefijoSKU = 'MM';", expect=1)
a = rep(a, "regimen: 'Responsable de IVA', centroCosto", "regimen: 'No responsable de IVA', centroCosto", expect=1)
a = rep(a, "responsables: ['VENDEDOR 1', 'VENDEDOR 2']", "responsables: ['Sofía Munévar', 'Andrés López', 'Daniela Torres']", expect=1)
a = rep(a, "const base = ['VENDEDOR 1', 'VENDEDOR 2'];", "const base = ['Sofía Munévar', 'Andrés López', 'Daniela Torres'];", expect=1)
a = re.sub(r"    users: \[\n      \{ id: 'us_ger'.*?\n    \]\n", """    users: [
      { id: 'us_and', nombre: 'Andrés López', perfil: 'gerencia', pin: 'zb7z7gyg', creado: '2026-01-01T00:00:00.000Z' },
      { id: 'us_dan', nombre: 'Daniela Torres', perfil: 'gerencia', pin: '822bacy7', creado: '2026-01-01T00:00:00.000Z' },
      { id: 'us_sof', nombre: 'Sofía Munévar', perfil: 'comercial', pin: 'fecgv4xh', creado: '2026-01-01T00:00:00.000Z' }
    ]
""", a, count=1, flags=re.S)
assert "us_and" in a
a = rep(a, "var TP_DATA = { nit: '', tel: '3169041345', wa: '3207021124', dir: '', ciudad: 'Ibagué, Tolima', email: 'mundomovilcase@gmail.com' };",
        "var TP_DATA = { nit: '1110568492-9', tel: '3142080396', wa: '3142080396', dir: 'Cra. 11 Sur #20-37, B. Ricaurte Parte Baja', ciudad: 'Ibagué, Tolima', email: 'mundomovilcase@gmail.com', rep_legal: 'Lizeth Daniela González Torres' };", expect=1)
# un solo local: datos en store/principal/*
a = re.sub(r"/\* AMINK: cada sede guarda.*?\nconst SEDES = .*?\nlet SEDE = .*?\n",
           "/* Mundo Móvil: un solo local; los datos van en store/principal/<sección> */\nconst SEDES = { principal: 'Mundo Móvil' };\nlet SEDE = 'principal';\n", a, count=1, flags=re.S)
assert "let SEDE = 'principal';" in a
a = rep(a, "  if (SEDE === 'todas' && SUPA_ON && (await supaToken())) return amkConsolidar();\n", "", expect=1)
a = rep(a, "'public/catalog_chapinero', 'public/catalog_modelia', 'public/logo'", "'public/catalog_principal', 'public/logo'", expect=1)
# acceso: cada persona con su PIN
a = rep(a, "const GER_PIN_EXTRA = '3sdthmiu';", "const GER_PIN_EXTRA = '';   /* sin PIN alterno */", expect=1)
a = rep(a, "if (c !== AMK_PIN) {", "if (c !== String(u.pin)) {", expect=1)
a = rep(a, "    goSede(u, u.sede);\n", "    goSede(u, SEDE);\n", expect=1)
i = a.index('\n/* ================= AMINK · Sedes independientes')
_fin = "try { amkBadge(); } catch (e) { } return out; }; })();\n"   # última línea de patches/sedes.js
j = a.index(_fin, i) + len(_fin)
a = a[:i] + (MM / 'patches/unico.js').read_text(encoding='utf-8') + a[j:]
for bad in ('chapinero', 'modelia', 'qgnmoeyrbic', 'AMK_PIN', '3sdthmiu'):
    left = [m.start() for m in re.finditer(bad, a, flags=re.I)]
    if left: print('admin aún tiene', bad, len(left), [a[k - 40:k + 30].replace('\n', ' ') for k in left[:3]])
(MM / 'site').mkdir(exist_ok=True)
(MM / 'site/admin.html').write_text(a, encoding='utf-8')

# ------------------------------------------------------------------ index.html
x = marca((AMK / 'site/index.html').read_text(encoding='utf-8'))
x = re.sub(r"const BRAND = \{.*?\n\};\n", """const BRAND = {
  nombre: 'Mundo Móvil',
  razon: 'Lizeth Daniela González Torres',
  nit: '1110568492-9',
  ciudad: 'Ibagué, Tolima',
  eslogan: 'Soluciones Tecnológicas',
  horario: 'Lun a sáb 9:00 a.m. – 8:00 p.m. · Dom 9:30 a.m. – 2:00 p.m.',
  whatsapp: '3142080396',     /* número principal: recibe los pedidos del catálogo */
  telefono: '',
  correo: 'mundomovilcase@gmail.com',
  contactos: [ { n: 'principal', t: '3142080396' }, { n: 'secundario', t: '3202516055' } ],
  sedes: [
    { n: 'Mundo Móvil', d: 'Cra. 11 Sur #20-37 · Barrio Ricaurte Parte Baja', q: 'Carrera 11 Sur 20-37, Ricaurte, Ibagué, Tolima', url: 'https://maps.app.goo.gl/YQ8JMcUQy32cuMPp8' }
  ],
  redes: [
    { n: 'Instagram', u: 'https://www.instagram.com/mundomovil11' },
    { n: 'Facebook',  u: 'https://www.facebook.com/share/1HuTpt9HWz/' },
    { n: 'TikTok',    u: 'https://www.tiktok.com/@mundomovil11' }
  ]
};
""", x, count=1, flags=re.S)
assert 'Ricaurte' in x
x = rep(x, "inList(['public/catalog_chapinero', 'public/catalog_modelia'])", "inList(['public/catalog_principal'])", expect=1)
x = rep(x, "todavía no existe el catálogo de ninguna sede. Entra una vez al admin con Chapinero o Modelia.", "todavía no existe el catálogo. Entra una vez al admin.", expect=1)
x = rep(x, "'Hola ' + c.n + ', vengo del catálogo web de '", "'Hola, vengo del catálogo web de '", expect=2)   # los contactos son líneas, no personas
x = rep(x, "<small>${esc(BRAND.ciudad)}</small>", "<small>${esc(BRAND.ciudad)}</small>${BRAND.horario ? `<small>${esc(BRAND.horario)}</small>` : ''}", expect=1)
# el logo de Mundo Móvil es más alto y detallado que el de AMINK: se muestra más grande
x = rep(x, "'<b>Sedes' + (BRAND.ciudad", "'<b>' + (BRAND.sedes.length === 1 ? 'Ubicación' : 'Sedes') + (BRAND.ciudad", expect=1)
x = rep(x, ".hero-logo{display:block;height:58px;", ".hero-logo{display:block;height:104px;", expect=1)
x = rep(x, ".hero-logo{height:84px;", ".hero-logo{height:150px;", expect=1)
x = rep(x, '<img class="wordmark" alt="Mundo Móvil Soluciones Tecnológicas" width="440" height="149">', '<img class="wordmark" alt="Mundo Móvil Soluciones Tecnológicas" width="440" height="275">', expect=1)
x = rep(x, '<img class="hero-logo" alt="" width="440" height="149">', '<img class="hero-logo" alt="" width="440" height="219">', expect=1)
for bad in ('amink', 'chapinero', 'modelia', 'qgnmoeyrbic', 'maría', 'estiwen', '3207021124', '3169041345'):
    left = [m.start() for m in re.finditer(bad, x, flags=re.I)]
    if left: print('index aún tiene', bad, len(left), [x[k - 40:k + 30].replace('\n', ' ') for k in left[:3]])
(MM / 'site/index.html').write_text(x, encoding='utf-8')
print('listo')
