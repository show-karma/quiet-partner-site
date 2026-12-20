/* Google Analytics 4 for quietsense.org, set up to store nothing on the visitor's device.
   - client_storage "none": GA sets no cookies.
   - The visitor ID lives in memory/sessionStorage for this tab only, so one visit reads as one user.
   - Google signals and ad personalization are off.
   Paste the GA4 Measurement ID below (Admin > Data streams > Web). Empty means GA stays off. */
(function () {
  var GA_ID = "G-DXWCS3XXNY";
  if (!/^G-[A-Z0-9]+$/.test(GA_ID)) return;

  var cid;
  try { cid = sessionStorage.getItem("qs_cid"); } catch (_) {}
  if (!cid) {
    cid = Math.floor(Math.random() * 2147483647) + "." + Math.floor(Date.now() / 1000);
    try { sessionStorage.setItem("qs_cid", cid); } catch (_) {}
  }

  window.dataLayer = window.dataLayer || [];
  function gtag() { dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag("js", new Date());
  gtag("config", GA_ID, {
    client_storage: "none",
    client_id: cid,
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
