// Decisions capture/rec.js makes about the browser, kept apart from them so scripts/test-gates.sh
// can run them without Chrome. No requires: the browser calls come in as arguments.

// A tab that opened during a take (L17). The screencast records only the take's own tab, so a tab the take's page
// opened ends the take. opener: 'this' (the take's page opened it), 'none' (no opener: a rel=noopener link, or a tab
// another agent opened), or 'other' (another tab opened it). With no opener, it counts as the take's own when it came
// within 3 s of the take's last click or key. ok: job.json new_tab_ok, address parts of tabs meant to open off camera.
// Returns 'stop', 'allowed' (named in new_tab_ok), or 'other' (not this take's: note it and carry on).
function newTabVerdict({ url, opener, sinceInput, ok }) {
  const ours = opener === 'this' || (opener === 'none' && sinceInput <= 3);
  if (!ours) return 'other';
  return (ok || []).some(s => s && String(url).includes(s)) ? 'allowed' : 'stop';
}

module.exports = { newTabVerdict };
