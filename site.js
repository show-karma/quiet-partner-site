{
  // Where signups go. FormSubmit emails each signup to this address.
  // Leave empty to keep the form in preview mode (nothing is sent).
  const SIGNUP_ENDPOINT = "https://formsubmit.co/ajax/mahesh@karmahq.org";

  const form = document.getElementById("join-form");
  if (form) {
    const err = form.querySelector(".err");
    const done = document.getElementById("join-done");
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      err.hidden = true;
      const data = Object.fromEntries(new FormData(form));
      if (!data.name.trim() || !/^\S+@\S+\.\S+$/.test(data.email.trim())) {
        err.textContent = "Please add your name and a working email address.";
        err.hidden = false;
        return;
      }
      if (data._honey) return;
      const btn = form.querySelector("button");
      btn.disabled = true;
      btn.textContent = "Sending…";
      try {
        if (SIGNUP_ENDPOINT) {
          const ctrl = new AbortController();
          const timer = setTimeout(() => ctrl.abort(), 45000);
          const res = await fetch(SIGNUP_ENDPOINT, {
            method: "POST",
            signal: ctrl.signal,
            headers: { "Content-Type": "application/json", Accept: "application/json" },
            body: JSON.stringify({
              name: data.name.trim(),
              email: data.email.trim(),
              organization: (data.org || "").trim(),
              _subject: "New Quietsense early partner: " + data.name.trim(),
              _template: "table",
              _captcha: "false",
            }),
          });
          clearTimeout(timer);
          const out = await res.json().catch(() => ({}));
          if (!res.ok || String(out.success) === "false") throw new Error(out.message || res.status);
        }
        done.querySelector("[data-name]").textContent = data.name.trim().split(" ")[0];
        form.hidden = true;
        done.hidden = false;
        form.reset();
      } catch {
        err.textContent = "That didn't go through. Please try again in a minute.";
        err.hidden = false;
      } finally {
        btn.disabled = false;
        btn.textContent = "Ask to join";
      }
    });
  }
}
