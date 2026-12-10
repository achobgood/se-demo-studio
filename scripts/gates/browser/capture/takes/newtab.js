// Test input (scripts/test-gates.sh): a click on a link that opens a new tab (L17). The screencast records only the
// take's own tab, so everything after the click would be missing from the video.
module.exports = async ({ page, click, sleep }) => {
  await click(400, 300, 50);
  page._openTab('https://docs.example.com/guide#cl_token=abc123', true);   // what the link does in the stand-in browser
  await sleep(1500);
  await click(500, 300, 50);
};
