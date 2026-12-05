/* Accordéon à deux niveaux pour la barre latérale de furo.
 *
 * Niveau 1 : les sections (légendes des toctree de l'accueil : Lyon 1,
 * CPE Lyon, Modélisation…). Un clic sur la légende ouvre la section et
 * ferme les autres.
 * Niveau 2 : les cours d'une section. Furo les déplie déjà avec une case à
 * cocher ; on ferme les autres cours de la section quand on en ouvre un.
 *
 * Au chargement, seule la section qui contient la page courante est
 * ouverte (toutes sont fermées sur l'accueil). Sans JavaScript, la barre
 * reste telle que furo la produit. */
(function () {
  "use strict";

  function setOpen(group, open) {
    group.caption.classList.toggle("sidebar-group--open", open);
    group.caption.setAttribute("aria-expanded", open ? "true" : "false");
    group.list.hidden = !open;
  }

  function init(tree, treeIndex) {
    var groups = [];
    tree.querySelectorAll(":scope > p.caption").forEach(function (caption, k) {
      var list = caption.nextElementSibling;
      if (!list || list.tagName !== "UL") return;
      var id = "sidebar-group-" + treeIndex + "-" + k;
      list.id = id;
      caption.classList.add("sidebar-group");
      caption.setAttribute("role", "button");
      caption.setAttribute("tabindex", "0");
      caption.setAttribute("aria-controls", id);
      var icon = document.createElement("span");
      icon.className = "sidebar-group__icon";
      icon.setAttribute("aria-hidden", "true");
      caption.appendChild(icon);
      groups.push({ caption: caption, list: list });
    });

    groups.forEach(function (g) {
      setOpen(g, !!g.list.querySelector("li.current"));
      function toggle() {
        var open = g.list.hidden;
        groups.forEach(function (o) { setOpen(o, o === g ? open : false); });
      }
      g.caption.addEventListener("click", toggle);
      g.caption.addEventListener("keydown", function (e) {
        if (e.key === "Enter" || e.key === " ") { e.preventDefault(); toggle(); }
      });

      // Niveau 2 : un seul cours déplié par section.
      var boxes = g.list.querySelectorAll(":scope > li.toctree-l1 > input.toctree-checkbox");
      boxes.forEach(function (box) {
        box.addEventListener("change", function () {
          if (!box.checked) return;
          boxes.forEach(function (o) { if (o !== box) o.checked = false; });
        });
      });
    });
  }

  function start() {
    document.querySelectorAll(".sidebar-tree").forEach(init);
  }
  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", start);
  } else {
    start();
  }
})();
