// La navegación completa permanece visible si JavaScript está deshabilitado.
const boton = document.querySelector('.toggle');
const menu = document.getElementById('menu');
const compacto = window.matchMedia('(max-width: 870px)');

function desplegar(abierto) {
  boton.setAttribute('aria-expanded', String(abierto));
  menu.hidden = compacto.matches && !abierto;
}

function ajustarMenu() {
  boton.hidden = !compacto.matches;
  desplegar(false);
}

ajustarMenu();
compacto.addEventListener('change', ajustarMenu);
boton.addEventListener('click', () => desplegar(menu.hidden));
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape' && compacto.matches && !menu.hidden) {
    desplegar(false);
    boton.focus();
  }
});
document.addEventListener('click', (event) => {
  if (!boton.contains(event.target)) desplegar(false);
});

// Las fichas y sus enlaces siguen disponibles sin JavaScript.
function iniciarArchivo() {
  const archivo = document.querySelector('.catalogue');
  if (!archivo) return;
  const campo = archivo.querySelector('input');
  const estado = archivo.querySelector('[role="status"]');
  const normalizar = texto => texto.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const fichas = Array.from(archivo.querySelectorAll('.shelf li'), nodo => ({
    nodo, texto: normalizar(nodo.textContent)
  }));
  function filtrar() {
    const palabras = normalizar(campo.value).split(/\s+/).filter(Boolean);
    let total = 0;
    for (const { nodo, texto } of fichas) {
      nodo.hidden = !palabras.every(palabra => texto.includes(palabra));
      if (!nodo.hidden) total++;
    }
    estado.textContent = total === 0
      ? 'Sin resultados. Probá con otro término o limpiá la búsqueda.'
      : total === 1 ? '1 informe' : total + ' informes';
  }
  campo.addEventListener('input', filtrar);
  archivo.querySelector('[data-limpiar]').addEventListener('click', () => {
    campo.value = '';
    filtrar();
    campo.focus();
  });
  archivo.querySelector('.query').hidden = false;
  filtrar();
}
iniciarArchivo();
