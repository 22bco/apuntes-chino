/* clase.js — lógica compartida de las clases (basico2/basico3).
   Extraído de basico3/clase05.html. Ver PLAN-MEJORAS.md Fase 1.1/1.2.

   Cada página define `window.audioMap = {texto: "archivo.mp3"}` en un <script>
   ANTES de cargar este archivo. Si no lo define, se hace fallback a
   /audio/mapping.json (mapa completo). Coloca este <script src> al final del body. */
(function () {
  'use strict';
  const AUDIO_BASE = '/audio/';
  let audioMap = window.audioMap || {};

  // Fallback Fase 1.2: si la página no trae audioMap inline, cargar el mapa completo.
  // (un audioMap vacío {} también cuenta como «sin mapa»)
  if (!window.audioMap || !Object.keys(window.audioMap).length) {
    fetch(AUDIO_BASE + 'mapping.json')
      .then(r => r.json())
      .then(m => { audioMap = m; })
      .catch(() => {});
  }

  window.speak = function (text) {
    const file = audioMap[text];
    if (file) { new Audio(AUDIO_BASE + file).play(); return; }
    const u = new SpeechSynthesisUtterance(text);
    u.lang = 'zh-CN'; u.rate = 0.8;
    speechSynthesis.speak(u);
  };

  /* Auto-link de hanzi → dong-chinese.com.
     Evita tener que escribir un <a> por carácter en el HTML (ver CONTEXT.md).
     Es idempotente: los caracteres que YA vienen dentro de un <a> (todas las clases
     de basico2/basico3 escritas a mano) se dejan intactos. */
  const HAN = /[一-鿿]/;
  const WIKI = 'https://www.dong-chinese.com/wiki/';

  document.querySelectorAll('.hz').forEach(root => {
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT);
    const pending = [];
    while (walker.nextNode()) {
      const node = walker.currentNode;
      if (node.parentElement.closest('a')) continue;   // ya enlazado a mano
      if (HAN.test(node.nodeValue)) pending.push(node);
    }
    pending.forEach(node => {
      const frag = document.createDocumentFragment();
      for (const ch of node.nodeValue) {
        if (HAN.test(ch)) {
          const a = document.createElement('a');
          a.href = WIKI + ch;
          a.target = '_blank';
          a.rel = 'noopener';
          a.textContent = ch;
          frag.appendChild(a);
        } else {
          frag.appendChild(document.createTextNode(ch));
        }
      }
      node.replaceWith(frag);
    });
  });

  // Botón 🔊 en cada celda/fragmento chino (td.hz en tablas, .hz dentro de diálogos).
  document.querySelectorAll('td.hz, .dialog .hz').forEach(el => {
    const text = el.textContent.trim();
    if (!text) return;
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.textContent = '🔊';
    btn.setAttribute('aria-label', 'Escuchar ' + text);
    btn.style.cssText = 'background:none;border:none;cursor:pointer;margin-left:6px;font-size:0.9em;opacity:0.5;';
    btn.onmouseover = () => btn.style.opacity = '1';
    btn.onmouseout = () => btn.style.opacity = '0.5';
    btn.onclick = (e) => { e.preventDefault(); e.stopPropagation(); speak(text); };
    el.appendChild(btn);
  });
  // Botón «Practicar esta clase»: abre la hoja de práctica de escritura filtrada por esta clase.
  (function () {
    const m = location.pathname.match(/\/(basico\d|intermedio\d)\/(clase\d+)\.html$/);
    if (!m || document.querySelector('a[href*="practica.html"]')) return;
    const a = document.createElement('a');
    a.className = 'practica-link';
    a.href = '/intermedio1/practica.html?clase=' + m[1] + '/' + m[2];
    a.textContent = '🖨️ Practicar esta clase (hoja de escritura)';
    const nav = document.querySelector('nav') || document.querySelector('header');
    if (nav) nav.insertAdjacentElement('afterend', a);
  })();
})();
