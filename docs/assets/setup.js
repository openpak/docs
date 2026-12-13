(() => {
  const panel = document.querySelector("#setup-picker");
  if (!panel) return;
  const fields = panel.querySelector("#setup-fields");
  const result = panel.querySelector("#setup-result");
  const labels = {device: "Console or app", os: "Operating system", cpu: "Processor"};
  const guides = {
    "switch-patcher": "#nintendo-switch", app: "../../app/",
    marina: "../emulators/marina/", quay: "../emulators/quay/"
  };
  function link(text, href) {
    const a = document.createElement("a");
    a.href = href;
    a.textContent = text;
    result.append(a);
  }
  function show(choice, firmware) {
    const {device, os, repo, files, tag} = choice;
    let guide = guides[repo] || "../" + repo.replace("-patcher", "") + "/";
    let note = "Development build. Check the guide for hardware requirements and known limits.";
    if (repo === "harbor") {
      guide = "#harbor-on-" + os.toLowerCase();
      note = "Use your own Switch keys, firmware and game dumps.";
      if (os === "Android") note += " Use Android 10 or later.";
    }
    if (repo === "switch-patcher") note = "Use emuMMC and firmware " + firmware + ". For a first install, download both files.";
    if (repo === "app") note = "Optional Android companion app. It does not run games.";
    const p = document.createElement("p");
    p.textContent = device + " · " + tag + " — " + note;
    result.append(p);
    link("1. Read the setup instructions", guide);
    for (const file of files) link("Download " + file, "https://github.com/openpak/" + repo + "/releases/download/" + tag + "/" + file);
    if (repo !== "app") link("Check game compatibility", "https://openpak.org/titles");
  }
  function build(choices, firmware, keys = Object.keys(labels)) {
    if (!keys.length) return show(choices[0], firmware);
    const [key, ...rest] = keys;
    const values = [...new Set(choices.map(c => c[key]))];
    if (!values[0]) return build(choices, firmware, rest);
    const label = document.createElement("label");
    label.textContent = labels[key];
    const select = document.createElement("select");
    select.name = key;
    if (values.length > 1) select.add(new Option("Choose…", ""));
    for (const value of values) select.add(new Option(value, value));
    label.append(select);
    fields.append(label);
    function update() {
      while (label.nextElementSibling) label.nextElementSibling.remove();
      result.replaceChildren();
      if (select.value) build(choices.filter(c => c[key] === select.value), firmware, rest);
    }
    select.addEventListener("change", update);
    update();
  }
  fetch(new URL("setup.json", document.currentScript.src), {cache: "no-cache"})
    .then(r => { if (!r.ok) throw Error(r.status); return r.json(); })
    .then(({choices, firmware}) => { build(choices, firmware); panel.hidden = false; })
    .catch(() => { panel.hidden = true; }); // The written guide remains usable offline.
})();
