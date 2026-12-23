(() => {
"use strict";
const $ = id => document.getElementById(id);
if (!$("pa-extra") || !$("pa-inc")) return;
const n = id => Number($(id).value);
const fmt = v => v.toLocaleString("bn-BD", {maximumFractionDigits: 2});
function updateTime() {
  const hours = n("pa-extra") * n("pa-days") * 52;
  $("pa-extra-value").textContent = fmt(n("pa-extra"));
  $("pa-days-value").textContent = fmt(n("pa-days"));
  $("pa-hours").textContent = fmt(hours) + " ঘণ্টা";
  $("pa-workdays").textContent = fmt(hours/8) + " দিন";
}
function updateReporting() {
  const incidents = n("pa-inc");
  for (const group of ["a", "b"]) {
    const rate = n("pa-rate-" + group);
    const reported = Math.round(incidents * rate / 100);
    $("pa-rate-" + group + "-value").textContent = fmt(rate);
    $("pa-" + group).textContent = fmt(reported) + "টি নথিভুক্ত";
    $("pa-" + group + "-un").textContent = fmt(incidents-reported) + "টি অপ্রতিবেদিত";
    $("pa-" + group + "-bar").style.width = (reported / incidents * 100) + "%";
  }
  $("pa-inc-value").textContent = fmt(incidents);
}
for (const id of ["pa-extra","pa-days"]) $(id).addEventListener("input",updateTime);
for (const id of ["pa-inc","pa-rate-a","pa-rate-b"]) $(id).addEventListener("input",updateReporting);
$("pa-reset").addEventListener("click", () => { $("pa-extra").value=3; $("pa-days").value=5; updateTime(); });
$("pa-report-reset").addEventListener("click", () => { $("pa-inc").value=100; $("pa-rate-a").value=10; $("pa-rate-b").value=70; updateReporting(); });
updateTime();
updateReporting();
})();
