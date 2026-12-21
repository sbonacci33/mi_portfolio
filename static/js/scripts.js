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
