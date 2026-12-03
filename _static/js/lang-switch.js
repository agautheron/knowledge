/* Bouton de changement de langue.
 *
 * Le site est construit deux fois : en français à la racine et en anglais
 * dans le sous-dossier en/. Le bouton renvoie vers la même page dans
 * l'autre langue. */
(function () {
  "use strict";

  function otherLanguageUrl() {
    var lang = (document.documentElement.lang || "fr").slice(0, 2);
    var rootRel = document.documentElement.dataset.content_root || "./";
    var root = new URL(rootRel, window.location.href).href;      // racine de la langue courante
    var page = window.location.href.slice(root.length);          // chemin relatif de la page
    var target;
    if (lang === "en") {
      target = root.replace(/en\/$/, "");
    } else {
      target = root + "en/";
    }
    return { lang: lang, href: target + page };
  }

  function makeButton(info) {
    var a = document.createElement("a");
    a.className = "lang-switch";
    a.href = info.href;
    var other = info.lang === "en" ? "fr" : "en";
    a.hreflang = other;
    a.textContent = other.toUpperCase();
    a.title = info.lang === "en" ? "Version française" : "English version";
    a.setAttribute("aria-label", a.title);
    return a;
  }

  document.addEventListener("DOMContentLoaded", function () {
    var info = otherLanguageUrl();
    // La barre d'icônes du contenu est visible sur grand écran comme sur mobile.
    var place = document.querySelector(".content-icon-container");
    if (place) {
      place.insertBefore(makeButton(info), place.firstChild);
    }
  });
})();
