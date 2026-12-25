# -*- coding: utf-8 -*-
"""Telo unorove stranky: od hlavicky po prihlasku. Paticka a skripty jsou spolecne.

Poradi sekci jde za otazkami, ktere si clovek pred koupi klade: co tam zazije,
jak se tam dostane, s kym jede, je to pro nej, kolik to stoji, komu to pomuze,
co jeste nevi. Posledni je prihlaska a za ni uz nic neodvadi.
Plne oranzove tlacitko znamena vsude hovor, obrysove brozuru.

Plochy se stridaji podle brandbooku, zadne dve stejne nejsou vedle sebe:
video, papir, kremova, papir, zluta, tyrkysova, zelena (program), kremova, zelena,
papir, zluta. Program stoji pred cenou: nejdriv co a kdy, pak za kolik.
Sekce #cesta ma styl prosincove stranky, jen se jinak proklikava.
Slozene zavorky vyplni build.py pres str.format.
"""

BROZURA = "https://curadafloresta.org/#brozura"

TELO = """<header class="hero band" id="hero">
  <div class="hero__obraz" aria-hidden="true">
    <picture>
      <source media="(max-width: 59.99rem)" srcset="{uvod_foto_vysoky}" />
      <img src="{uvod_foto_siroky}" alt="" width="1600" height="900"
           decoding="async" fetchpriority="high" />
    </picture>
    <video id="uvod-video" muted loop playsinline preload="none" tabindex="-1"
           data-siroky="{uvod_siroky}" data-vysoky="{uvod_vysoky}"></video>
  </div>
  <div class="hero__vrch">
    <a class="domu" href="https://curadafloresta.org/" data-i18n="hero.site">{hero_site}</a>
    <span class="hero__ovladace">
      <span class="jazyk">
        <button type="button" data-jazyk="cs" aria-pressed="true">CS</button>
        <button type="button" data-jazyk="en" aria-pressed="false">EN</button>
      </span>
      <button type="button" class="zvuk zvuk--maly" aria-pressed="false" aria-label="{zvuk_zap}">
        <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">
          <path class="zvuk__repro" d="M4 9v6h4l5 4V5L8 9H4z" />
          <g class="zvuk__vlny" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round">
            <path d="M16.5 8.5a5 5 0 0 1 0 7" /><path d="M19 6a8.5 8.5 0 0 1 0 12" />
          </g>
          <path class="zvuk__krizek" d="M16.5 9.5l5 5m0-5l-5 5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" />
        </svg>
      </button>
    </span>
    <img class="hero__znak" src="{znak}"
         alt="Cura da Floresta · União traz a força" width="300" height="298" />
  </div>
  <div class="hero__text">
    <h1>{h1a} {h1b} {h1c}</h1>
    {sub}
    <div class="hero__tlacitka">
      <a class="cta" href="#prihlaska" data-misto="hlavička" data-i18n="cta.hovor">{cta_hovor}</a>
      <a class="cta cta--duch" href="{brozura}" data-brozura="hlavička" data-i18n="cta.brozura">{cta_brozura}</a>
    </div>
  </div>
  <button type="button" class="hero__pauza" id="uvod-pauza" aria-pressed="false" hidden
          data-i18n="hero.pauza" data-i18n-attr="aria-label" aria-label="{pauza}">
    <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor">
      <path class="stat" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" /><path class="hrat" d="M8 5l11 7-11 7z" />
    </svg>
  </button>
</header>

<section class="faktapas band">
  <dl class="faktapas__mrizka">
    <div>{f_kdy}{f_kdy_v}</div>
    <div>{f_kde}{f_kde_v}</div>
    <div>{f_cena}{f_cena_v}</div>
    <div>{f_mist}{f_mist_v}</div>
    <div>{f_do}{f_do_v}</div>
  </dl>
</section>

<section class="bily band grain" id="kam" data-usek="usek.uvod">
  <div class="col col--siroky">
    <div class="listovani">
      {ceka_nadpis}
      <span class="listovani__sipky">
        <button type="button" data-listuj="-1" data-i18n="ceka.zpet" data-i18n-attr="aria-label" aria-label="{ceka_zpet}" disabled><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5l-7 7 7 7" /></svg></button>
        <button type="button" data-listuj="1" data-i18n="ceka.dal" data-i18n-attr="aria-label" aria-label="{ceka_dal}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9.5 5l7 7-7 7" /></svg></button>
      </span>
    </div>
    <ul class="zazitky" id="galerie" tabindex="0">
    {zazitky}
    </ul>
    <div class="kam">
      <div>
        {kam2_nadpis}
        {ceka_uvod}
        <figure class="prilet">
          <div class="prilet__okno">
            <img src="{prilet_foto}" alt="{prilet_alt}" data-i18n="prilet.alt" data-i18n-attr="alt" width="1120" height="630" loading="lazy" decoding="async" />
            <video id="prilet-video" muted loop playsinline preload="none" tabindex="-1" aria-hidden="true"
                   data-siroky="{prilet}" data-vysoky="{prilet}"></video>
            <button type="button" class="hero__pauza" id="prilet-pauza" aria-pressed="false" hidden
          data-i18n="hero.pauza" data-i18n-attr="aria-label" aria-label="{pauza}">
    <svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="currentColor">
      <path class="stat" d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" /><path class="hrat" d="M8 5l11 7-11 7z" />
    </svg>
  </button>
          </div>
        </figure>
      </div>
      <div class="mapa">
        {mapa}
        {mapa_zeme}
        <p class="mapa__popis">{mapa_popis}{mapa_stat}</p>
      </div>
    </div>
  </div>
</section>

@@CESTA@@

<section class="bily band grain" id="lide" data-usek="usek.lide">
  <div class="col col--siroky">
    {lide_nadpis}
    <div class="vedeni">
    {pruvodkyne}
    </div>
    {rodina_nadpis}
    <div class="lide">
    {lide}
    </div>
    <div class="vyzva">
      {vyzva_lide}
      <a class="cta" href="#prihlaska" data-misto="lidé" data-i18n="cta.hovor">{cta_hovor}</a>
    </div>
  </div>
</section>

<section class="denik band" id="denik" data-usek="usek.denik">
  <div class="col col--siroky denik__mrizka">
    {denik_foto}
    <div class="denik__text">
      {denik_nadpis}
      {denik_uvod}
      <dl>{denik_zapisy}</dl>
      {denik_pozn}
    </div>
    <div class="denik__fotky">{denik_fotky}</div>
  </div>
</section>

<section class="tyrkys band" id="provas" data-usek="usek.provas">
  <div class="bludiste" aria-hidden="true"></div>
  <div class="col col--siroky prokoho">
    {provas_nadpis}
    <div class="list grain">
      <div class="prokoho__ano">
        {prokoho_pro}
        <ul class="odrazky">
          {prokoho_pro_li}
        </ul>
      </div>
      <div class="prokoho__ne">
        {prokoho_neni}
        <ul class="odrazky odrazky--ne">
          {prokoho_neni_li}
        </ul>
        {provas_poctive}
      </div>
      <details class="rozbal list__bezpeci" id="bezpeci">
        <summary>{bezpeci_nadpis}</summary>
        {bezpeci_p2}
        {bezpeci_p1}
        {bezpeci_p3}
      </details>
    </div>
  </div>
</section>

<section class="tmavy band" id="program" data-usek="usek.program">
  <div class="col col--siroky program">
    <div class="program__hlava">
      {program_nadpis}
      {program_uvod}
      <div class="program__brozura">
        {program_brozura}
        <a class="cta cta--duch" href="{brozura}" data-brozura="program" data-i18n="cta.brozura">{cta_brozura}</a>
      </div>
    </div>
    <ol class="program__dny">
        {program_dny}
    </ol>
  </div>
</section>

<section class="papir band grain" id="cena" data-usek="usek.cena">
  <div class="bludiste bludiste--dal" aria-hidden="true"></div>
  <div class="col col--siroky">
    {cena_nadpis}
    <div class="cena">
      <div>
        <p class="castka">{cena_hlavni}{cena_hlavni_popis}</p>
        {cena_celkem}
        <div class="cena__tlacitka">
          <a class="cta" href="#prihlaska" data-misto="cena" data-i18n="cta.hovor">{cta_hovor}</a>
          <a class="cta cta--tmave" href="{brozura}" data-brozura="cena" data-i18n="cta.brozura">{cta_brozura}</a>
        </div>
        <details class="rozbal">
        <summary data-i18n="cena.platby">{cena_platby}</summary>
        <dl class="platby">
          <div>{pl1t}{pl1d}</div>
          <div>{pl2t}{pl2d}</div>
          <div>{pl3t}{pl3d}</div>
          <div>{pl4t}{pl4d}</div>
        </dl>
        </details>
      </div>
      <div class="sloupce">
        <div class="sloupce__ano">
          {vcene_nadpis}
          <ul class="odrazky">
          {vcene_li}
          </ul>
        </div>
        <div class="sloupce__ne">
          {neni_nadpis}
          <ul class="odrazky odrazky--ne">
          {neni_li}
          </ul>
        </div>
      </div>
    </div>
    {hloubka_nadpis_h3}
    <div class="nabidky">
      <div class="nabidka">
        {meka_foto}
        <div><div class="nabidka__hlava">{meka_h}{meka_cena}</div>
        {meka_p}</div>
      </div>
      <div class="nabidka">
        {hapaya_foto}
        <div><div class="nabidka__hlava">{hapaya_h}{hapaya_cena}</div>
        {hapaya_p}
        {hapaya_pozn}</div>
      </div>
    </div>
  </div>
</section>

<section class="bily band grain" id="otazky" data-usek="usek.otazky">
  <div class="col col--siroky ptame">
    <div>
      {otazky_nadpis}
      <div class="jacare-unor" aria-hidden="true"></div>
      <figure class="vzkazek">
        <blockquote class="ohlas__text">
          {ohlas_p2}
        </blockquote>
        <figcaption><a href="https://www.instagram.com/milinka7/" target="_blank"
          rel="noopener">@milinka7</a>, <span data-i18n="ohlas.kdo">{ohlas_kdo}</span></figcaption>
      </figure>
    </div>
    <div class="otazky">
    {otazky}
    {fakta_seznam}
      <details class="otazka otazka--stoji" id="stoji">
        {stoji_otazka}
        {stoji_uvod}
        <div class="stoji">
          <div class="stavba">{stoji_studna_foto}{stoji_studna_h}</div>
          <div class="stavba">{stoji_dum_foto}{stoji_dum_h}</div>
        </div>
      </details>
    </div>
  </div>
</section>

<section class="zluty band" id="prihlaska" data-usek="usek.prihlaska">
  <div class="cop cop--nahore" aria-hidden="true"></div>
  <div class="col col--siroky pridat">
    <div>
      {kroky_nadpis}
      <ol class="kroky">
        <li class="krok">{krok1h}{krok1p}</li>
        <li class="krok">{krok2h}{krok2p}</li>
        <li class="krok">{krok4h}{krok4p}</li>
      </ol>
      <div class="pridat__brozura">
        {brozura_vyzva}
        <a class="cta cta--tmave" href="{brozura}" data-brozura="přihláška" data-i18n="cta.brozura">{cta_brozura}</a>
      </div>
    </div>
    <div class="pridat__form">
      <div class="ruka" aria-hidden="true"></div>
      {form_nadpis}
      <div class="volame">{foto_karolina}{foto_tereza}{volame}</div>
      <form class="pole" id="f-prihlaska" novalidate>
        <div>
          <label for="f-jmeno" data-i18n="prih.jmeno">{prih_jmeno}</label>
          <input id="f-jmeno" name="jmeno" type="text" autocomplete="name" required />
        </div>
        <div>
          <label for="f-mail" data-i18n="prih.mail">{prih_mail}</label>
          <input id="f-mail" name="mail" type="email" autocomplete="email" required />
        </div>
        <div>
          <label for="f-tel" data-i18n="prih.tel">{prih_tel}</label>
          <input id="f-tel" name="tel" type="tel" autocomplete="tel" />
        </div>
        <details class="vzkaz">
          <summary data-i18n="prih.vic">{prih_vic}</summary>
        <div>
          <label for="f-zprava" data-i18n="prih.zprava">{prih_zprava}</label>
          <textarea id="f-zprava" name="zprava"></textarea>
        </div>
        <label class="zaskrtnout">
          <input type="checkbox" id="f-hloubka" />
          <span data-i18n="prih.hapaya">{prih_hapaya}</span>
        </label>
        </details>
        <div class="past" aria-hidden="true">
          <label for="f-firma">Firma</label>
          <input id="f-firma" name="firma" type="text" tabindex="-1" autocomplete="off" />
        </div>
        <div class="tlacitka">
          <button type="button" class="tlacitko" id="poslat-mail"
                  data-i18n="prih.odeslat">{prih_odeslat}</button>
          <button type="button" class="tlacitko tlacitko--druhe" id="poslat-wa"
                  data-i18n="prih.wa">{prih_wa}</button>
        </div>
        {prih_klid}
        <p class="formpozn" id="f-hlaska" role="status" hidden></p>
      </form>
      <div class="hotovo" id="f-hotovo" tabindex="-1" hidden>
        <strong data-i18n="prih.hotovo.h">{hotovo_h}</strong>
        {hotovo_p}
      </div>
    </div>
  </div>
  <div class="cop cop--dole" aria-hidden="true"></div>
</section>

<dialog class="okno" id="okno-brozura" aria-labelledby="okno-nadpis">
  <button type="button" class="okno__zavrit" data-zavri data-i18n="zavrit"
          data-i18n-attr="aria-label" aria-label="{zavrit}">&#215;</button>
  <h2 id="okno-nadpis" data-i18n="brozura.nadpis">{brozura_nadpis}</h2>
  {brozura_text}
  <form class="pole" id="brozura-form" novalidate>
    <div>
      <label for="b-mail" data-i18n="prih.mail">{prih_mail}</label>
      <input id="b-mail" name="email" type="email" autocomplete="email" inputmode="email" required />
    </div>
    <div class="past" aria-hidden="true">
      <label for="b-firma">Firma</label>
      <input id="b-firma" name="company" type="text" tabindex="-1" autocomplete="off" />
    </div>
    <div class="okno__overeni" id="b-overeni"></div>
    <button type="submit" class="tlacitko" data-i18n="brozura.odeslat">{brozura_odeslat}</button>
    {brozura_souhlas}
  </form>
  <p class="okno__stav" id="brozura-stav" role="status" tabindex="-1"></p>
</dialog>

<canvas class="plazi" id="had" data-kresba="{had_pas}" aria-hidden="true" hidden></canvas>
<p class="plazi__rec" id="had-rec" aria-hidden="true" hidden></p>
"""

# Video v uvodu: telefon dostane vyrez na vysku, pri omezenem pohybu nebo
# sporici dat zustane fotka. Tlacitkem jde kdykoli zastavit.
SKRIPT = """
(function () {
  function video(v, b) {
    var spojeni = navigator.connection || {}, stoji = false;
    if (!v || matchMedia("(prefers-reduced-motion: reduce)").matches || spojeni.saveData) return;
    function pust() {
      /* soubor se stahuje, az kdyz je video na obrazovce */
      if (!v.src) v.src = matchMedia("(max-width: 59.99rem)").matches ? v.dataset.vysoky : v.dataset.siroky;
      var p = v.play(); if (p && p.catch) p.catch(function () {});
    }
    v.addEventListener("playing", function () { v.classList.add("hraje"); b.hidden = false; });
    b.addEventListener("click", function () {
      stoji = !stoji;
      b.setAttribute("aria-pressed", String(stoji));
      if (stoji) v.pause(); else pust();
    });
    /* mimo obrazovku nema smysl dekodovat */
    if ("IntersectionObserver" in window) new IntersectionObserver(function (z) {
      if (!z[z.length - 1].isIntersecting) v.pause(); else if (!stoji) pust();
    }).observe(v); else pust();
  }
  video(document.getElementById("uvod-video"), document.getElementById("uvod-pauza"));
  video(document.getElementById("prilet-video"), document.getElementById("prilet-pauza"));

  /* ---- cesta: prvni zastavka je otevrena, dal se jde tlacitky ---- */
  var zast = [].slice.call(document.querySelectorAll(".zastavka"));
  var karta = document.getElementById("karta-cesta");
  var zpet = document.getElementById("trasa-zpet"), dal = document.getElementById("trasa-dal");
  function kde() {
    return zast.findIndex(function (z) { return z.getAttribute("aria-pressed") === "true"; });
  }
  function kroky() {
    var i = kde();
    zpet.disabled = i <= 0;
    dal.disabled = i === zast.length - 1;
  }
  if (zast.length && karta && zpet && dal) {
    zast[0].setAttribute("aria-pressed", "true");
    karta.querySelector('[data-klic="' + zast[0].getAttribute("data-cil") + '"]').hidden = false;
    karta.hidden = false;
    /* druhe kliknuti na otevrenou zastavku by kartu zavrelo a zustala by dira */
    document.addEventListener("click", function (e) {
      var z = e.target.closest && e.target.closest(".zastavka");
      if (z && z.getAttribute("aria-pressed") === "true") e.stopPropagation();
    }, true);
    zast.forEach(function (z) { z.addEventListener("click", kroky); });
    function jdi(o) {
      var z = zast[kde() + o];
      if (!z) return;
      z.click();
      var pas = document.querySelector(".trasa__pas");
      pas.scrollTo({ left: z.offsetLeft - pas.clientWidth / 2 + z.offsetWidth / 2, behavior: "smooth" });
    }
    zpet.addEventListener("click", function () { jdi(-1); });
    dal.addEventListener("click", function () { jdi(1); });
    kroky();
  }

  /* ---- dolni lista zmizi, kdyz uz je clovek u formulare ---- */
  var lista = document.getElementById("lista"), cil = document.getElementById("prihlaska");
  if (lista && cil && "IntersectionObserver" in window) new IntersectionObserver(function (z) {
    lista.toggleAttribute("data-u-cile", z[z.length - 1].isIntersecting);
  }).observe(cil);

  /* ---- brozura: okenko s jednim polem ---- */
  var okno = document.getElementById("okno-brozura");
  var form = document.getElementById("brozura-form");
  var stav = document.getElementById("brozura-stav");
  function t(k) { return TEXTY[document.documentElement.lang === "en" ? "en" : "cs"][k]; }
  function mer(u, v) { if (window.mer) window.mer(u, v); }
  function jazyk() { return document.documentElement.lang === "en" ? "en" : "cs"; }
  /* overeni cloveka a preklepy resi ochrana.js */
  var clovek = window.CdfOchrana.overeni(document.getElementById("b-overeni"), "brozura");
  var nechci = {};

  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("[data-brozura]");
    if (!a) return;
    mer("chci_brozuru", { misto: a.getAttribute("data-brozura") });
    /* stary prohlizec bez okenka jde odkazem na hlavni web */
    if (!okno || !okno.showModal) return;
    e.preventDefault();
    form.hidden = false;
    stav.textContent = "";
    okno.showModal();
    clovek.priprav(jazyk());
    document.getElementById("b-mail").focus();
  });
  okno.addEventListener("click", function (e) {
    if (e.target === okno || e.target.closest("[data-zavri]")) okno.close();
  });

  /* {X} v textu nahradi uzel, aby se adresa od cloveka nikdy nevlozila jako HTML */
  function napis(text, uzel) {
    var casti = text.split("{X}");
    stav.textContent = casti[0];
    if (uzel) { stav.appendChild(uzel); stav.append(casti[1] || ""); }
  }
  /* tlacitka pod hlaskou: [[klic textu, trida, co udelat], ...] */
  function volby(seznam) {
    var rada = document.createElement("span");
    rada.className = "okno__volby";
    seznam.forEach(function (v) {
      var b = document.createElement("button");
      b.type = "button"; b.className = v[1]; b.textContent = t(v[0]);
      b.addEventListener("click", v[2]);
      rada.appendChild(b);
    });
    stav.appendChild(rada);
  }
  var pole = document.getElementById("b-mail");
  /* kdyz clovek adresu sam prepisuje, nabidka opravy uz neplati */
  pole.addEventListener("input", function () { stav.textContent = ""; });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var adresa = pole.value.trim();
    if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]{2,}$/.test(adresa)) {
      napis(t("brozura.chyba.mail")); pole.focus(); return;
    }
    var navrh = nechci[adresa] ? "" : window.CdfOchrana.navrhni(adresa);
    if (!navrh) return posli(adresa);
    var uzel = document.createElement("strong"); uzel.textContent = navrh;
    napis(t("brozura.preklep"), uzel);
    volby([
      ["brozura.preklep.ano", "hlavni", function () { pole.value = navrh; posli(navrh); }],
      ["brozura.preklep.ne", "", function () { nechci[adresa] = true; posli(adresa); }]
    ]);
    stav.querySelector("button").focus();
  });
  function posli(adresa) {
    var tl = form.querySelector("button[type=submit]");
    if (tl.disabled) return;
    tl.disabled = true;
    stav.textContent = t("prih.odesilam");
    clovek.token(jazyk(), function () { stav.textContent = t("brozura.robot"); }).then(function (token) {
      stav.textContent = t("prih.odesilam");
      return window.fetch("/api/brozura", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: adresa, company: document.getElementById("b-firma").value,
          token: token, lang: jazyk() })
      });
    }).then(function (o) {
      return o.json().catch(function () { return {}; }).then(function (d) {
        if (d.error === "email") throw new Error("email");
        if (!o.ok || !d.ok || !(d.poslano || d.pdf)) throw new Error("vypadek");
        var uzel;
        if (d.poslano) {
          uzel = document.createElement("strong"); uzel.textContent = adresa;
          napis(t("brozura.hotovo"), uzel);
          volby([["brozura.oprav", "", function () {
            form.hidden = false; stav.textContent = ""; pole.focus();
          }]]);
        } else {
          uzel = document.createElement("a"); uzel.href = d.pdf; uzel.target = "_blank";
          uzel.rel = "noopener"; uzel.textContent = t("brozura.otevrit");
          napis(t("brozura.pdf"), uzel);
        }
        form.hidden = true;
        stav.focus();
        mer("brozura_odeslana", { vysledek: d.poslano ? "ok" : "pdf" });
      });
    }).catch(function (ch) {
      var spatna = ch.message === "email";
      napis(t(spatna ? "brozura.chyba.mail" : "brozura.chyba"));
      mer("brozura_odeslana", { vysledek: spatna ? "adresa" : "chyba" });
    }).then(function () { tl.disabled = false; });
  }

  /* ---- galerie: listuje se prstem, sipkami nebo tlacitky ---- */
  (function galerie() {
    var g = document.getElementById("galerie"), t = document.querySelectorAll("[data-listuj]");
    if (!g) return;
    function stav() {
      t[0].disabled = g.scrollLeft < 8;
      t[1].disabled = g.scrollLeft > g.scrollWidth - g.clientWidth - 8;
    }
    t.forEach(function (b) {
      b.addEventListener("click", function () {
        var krok = g.children[1].offsetLeft - g.children[0].offsetLeft;
        var kolik = Math.max(1, Math.floor(g.clientWidth / krok) - 1);
        g.scrollBy({ left: b.dataset.listuj * krok * kolik,
          behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
      });
    });
    g.addEventListener("scroll", stav, { passive: true });
    window.addEventListener("resize", stav);
    stav();
  })();

  /* ---- had z brandbooku se obcas proplazi pres obrazovku ----
     Kresba je narovnana podel osy tela (had-pas.png) a po kouscich se klade na
     klikatou drahu, takze telo jde presne tudy, kudy prosla hlava. */
  (function had() {
    var c = document.getElementById("had");
    if (!c || !c.getContext) return;
    /* had se ukazuje vsem stejne, i tem, kdo maji v telefonu omezeny pohyb (prani Terezy) */
    var g = c.getContext("2d"), kresba = null, zije = null, veta = 0, rec = document.getElementById("had-rec");
    var POPRVE = 14000, MEZI = 55000;
    /* na telefonu se stranka projede rychleji, had proto vyleze driv a casteji */
    if (document.documentElement.clientWidth < 700) { POPRVE = 6000; MEZI = 30000; }
    /* ?had v adrese: ukazka, vyleze hned a vraci se po chvili */
    if (/[?&]had\\b/.test(location.search)) { POPRVE = 1500; MEZI = 4000; }
    function pozdeji(ms) { setTimeout(vyraz, ms); }
    function rusi() {
      var a = document.activeElement;
      return document.hidden || (okno && okno.open) || document.querySelector("#pristav:not([hidden])")
        || (a && /^(INPUT|TEXTAREA)$/.test(a.tagName));
    }
    function vyraz() {
      if (rusi()) return pozdeji(8000);
      if (kresba) return plaz();
      var o = new Image();
      o.onload = function () { kresba = o; plaz(); };
      o.src = c.dataset.kresba;
    }
    /* Drahy jako body v podilech obrazovky, zacatek i konec lezi mimo ni.
       Kazda se jeste nahodne zrcadli, obraci a trochu posune. */
    var DRAHY = [
      [[-0.15, 0.5], [0.3, 0.42], [0.7, 0.58], [1.15, 0.48]],                          /* napric */
      [[-0.12, 0.05], [0.25, 0.3], [0.6, 0.62], [0.85, 0.85], [1.05, 1.2]],            /* sikmo */
      [[0.12, 1.2], [0.16, 0.7], [0.45, 0.35], [0.8, 0.65], [0.86, 1.2]],              /* obloukem zdola dolu */
      [[-0.15, 0.7], [0.3, 0.75], [0.62, 0.6], [0.6, 0.28], [0.38, 0.28], [0.36, 0.6], [0.7, 0.78], [1.15, 0.65]], /* smycka */
      [[0.8, -0.2], [0.84, 0.2], [0.72, 0.5], [0.86, 0.8], [0.8, 1.2]],                /* shora dolu po strane */
      [[-0.15, 0.25], [0.45, 0.2], [0.82, 0.32], [0.8, 0.6], [0.4, 0.68], [-0.15, 0.75]], /* vleze, otoci se a vrati */
      [[1.15, 0.2], [0.6, 0.25], [0.25, 0.4], [0.3, 0.75], [0.5, 1.25]]                /* zprava do dolni hrany */
    ];
    var minula = -1;

    function draha(W, H, uzky, delka, KROK) {
      var k; do { k = Math.floor(Math.random() * DRAHY.length); } while (k === minula);
      minula = k;
      var zx = Math.random() < 0.5, zy = Math.random() < 0.5;
      var b = DRAHY[k].map(function (q, i, v) {
        var kraj = i === 0 || i === v.length - 1, o = kraj ? 0 : (Math.random() - 0.5) * 0.1;
        return [(zx ? 1 - q[0] : q[0]) * W + o * W, (zy ? 1 - q[1] : q[1]) * H + o * H];
      });
      if (Math.random() < 0.5) b.reverse();
      /* za koncem draha pokracuje rovne, aby z obrazovky vylezl i ocas */
      var n = b.length, kx = b[n - 1][0] - b[n - 2][0], ky = b[n - 1][1] - b[n - 2][1], kd = Math.hypot(kx, ky);
      b.push([b[n - 1][0] + kx / kd * (delka + 80), b[n - 1][1] + ky / kd * (delka + 80)]);
      /* hladka krivka body (Catmull-Rom), vzorkovana huste */
      var osa = [];
      for (var i = 0; i < b.length - 1; i++) {
        var p0 = b[i - 1] || b[i], p1 = b[i], p2 = b[i + 1], p3 = b[i + 2] || p2;
        for (var t = 0; t < 1; t += 0.004) {
          osa.push([0, 1].map(function (d) {
            return 0.5 * (2 * p1[d] + (p2[d] - p0[d]) * t + (2 * p0[d] - 5 * p1[d] + 4 * p2[d] - p3[d]) * t * t
              + (3 * p1[d] - p0[d] - 3 * p2[d] + p3[d]) * t * t * t);
          }));
        }
      }
      /* na krivku se pridava vlneni do stran */
      var A = (uzky ? 16 : 34) * (0.8 + Math.random() * 0.5), vlna = (uzky ? 280 : 520) * (0.85 + Math.random() * 0.4);
      var faze = Math.random() * 6.28, s = 0, vln = [];
      for (i = 1; i < osa.length - 1; i++) {
        var dx = osa[i + 1][0] - osa[i - 1][0], dy = osa[i + 1][1] - osa[i - 1][1], m = Math.hypot(dx, dy) || 1;
        s += Math.hypot(osa[i][0] - osa[i - 1][0], osa[i][1] - osa[i - 1][1]);
        var o = A * Math.sin(s / vlna * 6.283 + faze);
        vln.push([osa[i][0] - dy / m * o, osa[i][1] + dx / m * o]);
      }
      /* body po stejnych kouscich delky, ostre zatacky se vyhladi, aby se telo nelamalo */
      function vzorky(v) {
        var ven = [v[0]], zb = 0;
        for (var i = 1; i < v.length; i++) {
          var a = v[i - 1], e = v[i], us = Math.hypot(e[0] - a[0], e[1] - a[1]), u = KROK - zb;
          for (; u <= us; u += KROK) ven.push([a[0] + (e[0] - a[0]) * u / us, a[1] + (e[1] - a[1]) * u / us]);
          zb = us - (u - KROK);
        }
        return ven;
      }
      function vyhlad(v, r) {
        return v.map(function (_, i) {
          var m = Math.min(r, i, v.length - 1 - i), x = 0, y = 0;
          for (var q = i - m; q <= i + m; q++) { x += v[q][0]; y += v[q][1]; }
          return [x / (2 * m + 1), y / (2 * m + 1)];
        });
      }
      var body = vzorky(vln), r = Math.round((uzky ? 75 : 66) / KROK);
      body = vzorky(vyhlad(vyhlad(body, r), r));
      c.dataset.draha = k;
      return body;
    }

    function plaz() {
      var W = document.documentElement.clientWidth, H = window.innerHeight, uzky = W < 700;
      var tl = uzky ? 46 : 64;                         /* tloustka na obrazovce */
      var vk = kresba.height / 2;                       /* obrazek ma dva pruhy: pro cestu doprava a doleva */
      var mer = tl / vk, delka = kresba.width * mer, KROK = 3, kus = KROK / mer;
      var dpr = Math.min(window.devicePixelRatio || 1, 2);
      c.width = W * dpr; c.height = H * dpr;
      var body = draha(W, H, uzky, delka, KROK), konec = (body.length - 3) * KROK;
      /* podle smeru se vybere pruh, ve kterem napis Yaka Huni Kuin neni vzhuru nohama */
      var doprava = 0;
      for (var q = 1; q < body.length; q++) {
        if (body[q][0] > 0 && body[q][0] < W && body[q][1] > 0 && body[q][1] < H) doprava += body[q][0] - body[q - 1][0];
      }
      var pruh = doprava >= 0 ? 0 : vk;
      var rychlost = (uzky ? 110 : 150) * (0.85 + Math.random() * 0.35);
      var hlava = 0, minule = 0, tempo = 1, stoji = 0;   /* stoji = do kdy had ceka po kliknuti */
      zije = { tl: tl, body: [], klik: function (x, y) {
        if (stoji) { stoji = 1; return; }                /* druhe kliknuti ho hned vyplasi */
        stoji = performance.now() + 4200; mluv(x, y, tl);
      } };
      c.hidden = false;
      requestAnimationFrame(function kresli(t) {
        var dt = minule ? Math.min(0.05, (t - minule) / 1000) : 0; minule = t;
        var chci = !stoji ? 1 : t < stoji ? 0 : 4.5;     /* leze, ceka, utika */
        if (chci > 1) rec.hidden = true;
        tempo += (chci - tempo) * Math.min(1, dt * 7);
        hlava += dt * rychlost * tempo;
        zije.body.length = 0;
        if (hlava > konec || document.hidden || (okno && okno.open)) {
          c.hidden = rec.hidden = true; zije = null; document.documentElement.style.cursor = "";
          return pozdeji(MEZI + Math.random() * 30000 * (MEZI > 10000));
        }
        g.setTransform(1, 0, 0, 1, 0, 0);
        g.clearRect(0, 0, c.width, c.height);
        for (var sx = 0; sx < kresba.width; sx += kus) {
          var s = (hlava - delka + sx * mer) / KROK, i = Math.floor(s);
          if (i < 1 || i + 2 >= body.length) continue;
          var a = body[i], b = body[i + 1], f = s - i, p = body[i - 1], n = body[i + 2];
          var bx = a[0] + (b[0] - a[0]) * f, by = a[1] + (b[1] - a[1]) * f;
          if (bx < -tl || bx > W + tl || by < -tl || by > H + tl) continue;
          zije.body.push(bx, by);
          var u = Math.atan2(n[1] - p[1], n[0] - p[0]), co = Math.cos(u) * dpr, si = Math.sin(u) * dpr;
          g.setTransform(co, si, -si, co, bx * dpr, by * dpr);
          var sirka = Math.min(kus, kresba.width - sx);
          g.drawImage(kresba, sx, pruh, sirka, vk, -0.6, -tl / 2, sirka * mer + 1.2, tl);
        }
        if (stoji && t < stoji && Math.floor(t / 160) % 4 !== 3) jazyk(body, hlava / KROK, tl, dpr);
        requestAnimationFrame(kresli);
      });
    }

    /* ---- kliknuti: had se zastavi, vyplazne jazyk, neco rekne a utece ---- */
    function jazyk(body, i, tl, dpr) {
      var k = Math.min(body.length - 2, Math.max(2, Math.floor(i))), a = body[k - 2], b = body[k];
      var u = Math.atan2(b[1] - a[1], b[0] - a[0]), d = tl * 0.42;
      g.setTransform(Math.cos(u) * dpr, Math.sin(u) * dpr, -Math.sin(u) * dpr, Math.cos(u) * dpr, b[0] * dpr, b[1] * dpr);
      g.strokeStyle = "#ED6E2C"; g.lineWidth = tl * 0.06; g.lineCap = "round"; g.beginPath();
      g.moveTo(-2, 0); g.lineTo(d, 0); g.lineTo(d * 1.5, -d * 0.35); g.moveTo(d, 0); g.lineTo(d * 1.5, d * 0.35); g.stroke();
    }
    function mluv(x, y, tl) {
      veta = veta % 4 + 1;
      rec.textContent = t("had." + veta);
      rec.hidden = false;
      var W = document.documentElement.clientWidth, w = rec.offsetWidth, h = rec.offsetHeight;
      rec.style.left = Math.max(12, Math.min(W - w - 12, x - w / 2)) + "px";
      rec.style.top = (y - tl - h > 80 ? y - tl - h : y + tl) + "px";
      mer("had_klik", { veta: veta });
    }
    /* platno kliky nechyta, takze tlacitka a odkazy pod hadem funguji dal */
    function trefa(e) {
      if (!zije || (e.target.closest && e.target.closest("a,button,input,textarea,label,summary,dialog"))) return false;
      var d = zije.tl * 0.5 + (e.pointerType === "touch" ? 10 : 3), b = zije.body;
      for (var i = 0; i < b.length; i += 2) if (Math.hypot(b[i] - e.clientX, b[i + 1] - e.clientY) < d) return true;
      return false;
    }
    var dole = null;
    document.addEventListener("pointerdown", function (e) { dole = [e.clientX, e.clientY]; });
    document.addEventListener("pointerup", function (e) {
      if (dole && Math.hypot(e.clientX - dole[0], e.clientY - dole[1]) < 10 && trefa(e)) zije.klik(e.clientX, e.clientY);
      dole = null;
    });
    document.addEventListener("pointermove", function (e) {
      if (zije && e.pointerType === "mouse") document.documentElement.style.cursor = trefa(e) ? "pointer" : "";
    });
    pozdeji(POPRVE);
  })();
})();
"""
