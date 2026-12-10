// Test input (scripts/test-gates.sh): a tab with no opener opens just after the take's click, as a rel=noopener link
// or another agent's tab in the shared Chrome would. rec.js cannot tell which, so it notes the tab and the take goes on.
module.exports = async ({ page, click, sleep }) => {
  await click(400, 300, 50);
  page._openTab('https://docs.example.com/guide#cl_token=abc123', false);
  await sleep(1500);
  await click(500, 300, 50);
};
