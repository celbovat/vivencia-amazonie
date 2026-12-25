/* Společné pro formuláře: překlepy v e-mailu a ověření, že píše člověk.
   Kopie z repa curadafloresta-novy-web (assets/js/ochrana.js), měnit obě naráz. */
(function (koren) {
  /* Veřejný klíč Turnstile. Prázdný = ověření se nenačítá a brožura
     se místo e-mailu vydá na stránce. */
  var SITEKEY = "0x4AAAAAAHBTe754xqQ7G1fK";

  /* ---- překlepy: jen nabídnout, nikdy neblokovat ---- */
  var JISTE = {
    "gmaiil.com": "gmail.com", "gmail.cz": "gmail.com", "gmail.con": "gmail.com",
    "gmail.co": "gmail.com", "gmail.cm": "gmail.com", "googlemail.con": "gmail.com",
    "seznam.com": "seznam.cz", "seznam.sk": "seznam.cz", "sezna.cz": "seznam.cz"
  };
  var ZNAME = ["gmail.com", "seznam.cz", "email.cz", "centrum.cz", "atlas.cz", "volny.cz", "tiscali.cz",
    "outlook.com", "hotmail.com", "icloud.com", "yahoo.com", "centrum.sk", "zoznam.sk"];
  /* skutečné domény, které se jen podobají */
  var PRAVE = ["mail.cz", "email.com", "ymail.com", "mail.com", "hmail.com", "outlook.cz", "hotmail.cz",
    "yahoo.ca", "atlas.sk", "zoznam.cz"];

  function vzdalenost(a, b) {
    var d = [], i, j;
    for (i = 0; i <= a.length; i++) { d[i] = [i]; }
    for (j = 0; j <= b.length; j++) { d[0][j] = j; }
    for (i = 1; i <= a.length; i++) for (j = 1; j <= b.length; j++) {
      var c = a[i - 1] === b[j - 1] ? 0 : 1;
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + c);
      if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1])
        d[i][j] = Math.min(d[i][j], d[i - 2][j - 2] + 1);
    }
    return d[a.length][b.length];
  }

  /* Vrátí opravenou adresu, nebo "" když je všechno v pořádku. */
  function navrhni(email) {
    var s = String(email || "").trim(), z = s.lastIndexOf("@");
    if (z < 1) return "";
    var domena = s.slice(z + 1).toLowerCase(), oprava = JISTE[domena] || "";
    if (!oprava) {
      if (ZNAME.indexOf(domena) >= 0 || PRAVE.indexOf(domena) >= 0) return "";
      var nej = 3;
      ZNAME.forEach(function (k) {
        var tecka = k.lastIndexOf("."), v = vzdalenost(domena, k);
        var smi = v === 1 || (v === 2 && tecka >= 6 && domena.slice(-3) === k.slice(-3));
        if (smi && v < nej) { nej = v; oprava = k; }
      });
    }
    return oprava ? s.slice(0, z + 1) + oprava : "";
  }

  /* ---- ověření člověka ---- */
  var nacitani = null;
  function skript() {
    if (!nacitani) nacitani = new Promise(function (ok, ne) {
      var s = document.createElement("script");
      s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js?render=explicit";
      s.async = true;
      s.onload = function () { koren.turnstile ? ok(koren.turnstile) : ne(new Error("turnstile")); };
      s.onerror = function () { nacitani = null; ne(new Error("turnstile")); };
      document.head.appendChild(s);
    });
    return nacitani;
  }

  /* overeni(prvek, akce): připraví ověření a vrátí funkci token(jazyk, vyzva).
     Ta čeká nejvýš 15 s (na živém webu trvalo ověření i 6 s), a když se ověření nepovede, vrátí "". Formulář se
     odešle vždycky, jen server pak místo e-mailu vydá brožuru rovnou.
     Když si Turnstile řekne o kliknutí, zavolá se vyzva() a čeká se déle. */
  function overeni(prvek, akce) {
    var id = null, hotovy = "", ceka = null, klika = false, spusteno = false;
    function dej(t) { hotovy = t; if (ceka) { var c = ceka; ceka = null; c(t); } }
    function priprav(jazyk) {
      if (spusteno || !SITEKEY) return;
      spusteno = true;
      skript().then(function (ts) {
        id = ts.render(prvek, {
          sitekey: SITEKEY, action: akce, language: jazyk === "en" ? "en" : "cs",
          appearance: "interaction-only",
          /* běžné políčko má nejmíň 300 px, do užší karty na mobilu patří menší */
          size: prvek.parentNode.clientWidth < 300 ? "compact" : "flexible",
          callback: function (t) { klika = false; dej(t); },
          "expired-callback": function () { hotovy = ""; },
          "before-interactive-callback": function () { klika = true; if (ceka && ceka.vyzva) ceka.vyzva(); },
          "error-callback": function () { klika = false; dej(""); return true; },
          "unsupported-callback": function () { klika = false; dej(""); }
        });
      }).catch(function () { spusteno = false; dej(""); });
    }
    function token(jazyk, vyzva) {
      if (!SITEKEY) return Promise.resolve("");
      priprav(jazyk);
      return new Promise(function (ok) {
        if (hotovy) return ok(hotovy);
        var cas;
        function konec(t) { clearTimeout(cas); ceka = null; ok(t); }
        function hlidej(ms) { clearTimeout(cas); cas = setTimeout(function () { konec(""); }, ms); }
        ceka = konec;
        ceka.vyzva = function () { hlidej(90000); if (vyzva) vyzva(); };
        if (klika) ceka.vyzva(); else hlidej(15000);
      }).then(function (t) {
        /* token platí jen jednou, pro další odeslání si vzít nový */
        hotovy = "";
        if (id !== null) setTimeout(function () { try { koren.turnstile.reset(id); } catch (e) {} }, 0);
        return t;
      });
    }
    return { priprav: priprav, token: token };
  }

  var api = { navrhni: navrhni, overeni: overeni };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  koren.CdfOchrana = api;
})(typeof window !== "undefined" ? window : globalThis);
