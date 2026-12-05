// Menu que aparece no topo de todas as páginas, para passar de uma para outra.
(function () {
  var noPainel = location.protocol !== "file:";
  var pasta = noPainel ? "/" : new URL(".", document.currentScript.src).href;
  // Aberto como arquivo: passa pelo painel.html, que entra no painel se estiver ligado ou explica como ligar.
  var painel = noPainel ? "/" : new URL("../ferramentas/painel.html", pasta).href;
  var itens = [["painel", "Painel", painel + "#aprovar"], ["prontos", "Vídeos prontos", painel + "#prontos"],
               ["modelos", "Vozes e modelos", pasta + "MODELOS.html"], ["como", "Como usar", pasta + "COMO-USAR.html"]];
  var aqui = document.currentScript.getAttribute("data-aqui");
  var nav = document.createElement("nav");
  nav.setAttribute("aria-label", "Páginas");
  nav.style.cssText = "display:flex;flex-wrap:wrap;justify-content:center;gap:10px;padding:12px;background:#0F1230;border-bottom:3px solid #E0A63F";
  var links = itens.map(function (i) {
    var a = document.createElement("a");
    a.textContent = i[1];
    a.href = i[2];
    nav.appendChild(a);
    return [i[0], a];
  });
  // no painel, o botão aceso acompanha a aba: "Vídeos prontos" é uma aba dele
  function pintar() {
    var agora = aqui === "painel" && location.hash === "#prontos" ? "prontos" : aqui;
    links.forEach(function (l) {
      var atual = l[0] === agora;
      if (atual) l[1].setAttribute("aria-current", "page"); else l[1].removeAttribute("aria-current");
      l[1].style.cssText = "font:700 19px/1.2 system-ui,sans-serif;text-decoration:none;padding:14px 20px;border-radius:12px;border:2px solid #E0A63F;" +
        (atual ? "background:#E0A63F;color:#16193A" : "color:#FBF3E2");
    });
  }
  pintar();
  addEventListener("hashchange", pintar);
  document.body.insertBefore(nav, document.body.firstChild);
})();
