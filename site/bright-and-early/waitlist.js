// Sends the waitlist form without leaving the page. Without JavaScript the form posts normally.
const form = document.querySelector('form[name="bright-and-early-waitlist"]');
const said = document.querySelector('.said');
form?.addEventListener('submit', async (event) => {
  event.preventDefault();
  const button = form.querySelector('button');
  button.disabled = true;
  said.textContent = '';
  try {
    const response = await fetch('/bright-and-early/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
      body: new URLSearchParams(new FormData(form)).toString(),
    });
    if (!response.ok) throw new Error(String(response.status));
    form.hidden = true;
    said.textContent = "You're on the list. We'll email you when it's ready.";
  } catch {
    said.textContent = "That didn't go through. Try again, or email contact@wildmeridianusa.com and we'll add you.";
    button.disabled = false;
  }
});
