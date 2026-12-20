/* Google Analytics 4 for quietsense.org, set up so GA stores no cookies.
   gtag ignores "no cookies" settings, so GA's own cookies (_ga, _ga_<id>) are caught
   before they reach the browser and kept in sessionStorage for this tab only.
   Closing the tab forgets the visitor. Other cookies pass through untouched.
   Google signals and ad personalization are off. Empty GA_ID means GA stays off. */
(function () {
  var GA_ID = "G-DXWCS3XXNY";
  if (!/^G-[A-Z0-9]+$/.test(GA_ID)) return;

  var KEY = "qs_ga_jar";
  var native = Object.getOwnPropertyDescriptor(Document.prototype, "cookie");
  if (!native || !native.configurable) return;
  var jar = {};
  try { jar = JSON.parse(sessionStorage.getItem(KEY) || "{}") || {}; } catch (_) { jar = {}; }
  function save() { try { sessionStorage.setItem(KEY, JSON.stringify(jar)); } catch (_) {} }
  function isGA(name) { return name === "_ga" || name.indexOf("_ga_") === 0 || name === "_gid" || name.indexOf("_gat") === 0; }

  Object.defineProperty(document, "cookie", {
    configurable: true,
    get: function () {
      var real = native.get.call(document);
      var mine = Object.keys(jar).map(function (k) { return k + "=" + jar[k]; }).join("; ");
      return real && mine ? real + "; " + mine : real || mine;
    },
    set: function (v) {
      var first = String(v).split(";")[0];
      var eq = first.indexOf("=");
      var name = (eq < 0 ? first : first.slice(0, eq)).trim();
      if (!isGA(name)) return native.set.call(document, v);
      var val = eq < 0 ? "" : first.slice(eq + 1).trim();
      var expired = /expires=([^;]+)/i.exec(v);
      var maxAge = /max-age=(-?\d+)/i.exec(v);
      if (!val || (maxAge && +maxAge[1] <= 0) || (expired && new Date(expired[1]) < new Date())) delete jar[name];
      else jar[name] = val;
      save();
    }
  });

  /* Newer gtag also writes _ga_<id> through the Cookie Store API, which the shim above
     can't see. Hiding it makes gtag fall back to document.cookie. Nothing else here uses it. */
  try { Object.defineProperty(window, "cookieStore", { value: undefined, configurable: true }); } catch (_) {}

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("js", new Date());
  gtag("config", GA_ID, {
    allow_google_signals: false,
    allow_ad_personalization_signals: false
  });

  var s = document.createElement("script");
  s.async = true;
  s.src = "https://www.googletagmanager.com/gtag/js?id=" + GA_ID;
  document.head.appendChild(s);

  /* Count trial signups from the embedded Tally form as GA's recommended sign_up event. */
  window.addEventListener("message", function (e) {
    if (typeof e.data !== "string" || e.data.indexOf("Tally.FormSubmitted") < 0) return;
    gtag("event", "sign_up", { method: "tally_trial_form" });
  });
})();
