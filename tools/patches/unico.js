
/* ================= Mundo Móvil · un solo local, perfiles Gerencia y Caja ================= */
/* Todo se guarda en Supabase bajo store/principal/<sección>; el catálogo público en public/catalog_principal.
   shortcut: los PIN van fijos en el código (como en AMINK); para cambiarlos hay que editar AMK_USERS y volver a publicar. */
var AMK_USERS = [
  { id: 'us_and', nombre: 'Andrés López', perfil: 'gerencia', pin: 'zb7z7gyg', desc: 'Gerencia · todo el sistema · pide PIN' },
  { id: 'us_dan', nombre: 'Daniela Torres', perfil: 'gerencia', pin: '822bacy7', desc: 'Gerencia · todo el sistema · pide PIN' },
  { id: 'us_sof', nombre: 'Sofía Munévar', perfil: 'comercial', pin: 'fecgv4xh', desc: 'Caja · ventas, caja, facturas y clientes · pide PIN' }
];
var AMK_NOMBRE = { principal: 'Mundo Móvil' };
PERFILES.comercial = '💵 Caja'; delete PERFILES.bodega;
/* Caja ve lo mismo que una sede en AMINK: todo menos configuración, finanzas, campañas y comisiones (sin costos ni anulaciones) */
MENU_PERFIL.comercial = MENU_DEF.map(m => m.id).filter(id => !['config', 'finanzas', 'campanas', 'comisiones'].includes(id));

function amkPrepSede() {
  const c = S.config; c.users = (c.users || []).filter(u => AMK_USERS.some(a => a.id === u.id));
  AMK_USERS.forEach(u => { const x = c.users.find(y => y.id === u.id), d = { nombre: u.nombre, perfil: u.perfil, pin: u.pin }; if (x) Object.assign(x, d); else c.users.push(Object.assign({ id: u.id, creado: nowISO() }, d)); });
  save('config');
}
/* se llama al entrar: recarga los datos desde la nube con la sesión ya verificada */
async function amkUsar(sede) {
  clearTimeout(saveTimer); try { await flush(); } catch (e) { }
  dirty.clear(); DBX = null;
  S = JSON.parse(JSON.stringify(DEFAULTS));
  await initStore();
  await supaStart();
  amkPrepSede();
}
