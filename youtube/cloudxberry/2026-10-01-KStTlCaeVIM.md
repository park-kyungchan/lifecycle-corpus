---
title: "HTMX Will Finally Make Sense After This Video"
channel: "Cloud X Berry"
video_id: "KStTlCaeVIM"
url: "https://www.youtube.com/watch?v=KStTlCaeVIM"
upload_date: "2026-10-01"
duration: "4:42"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# HTMX Will Finally Make Sense After This Video

[00:00] To understand HTMX, it helps to know why it exists in the first place. Over the 2010s, the web shifted heavily towards single page applications with frameworks like Angular, React, and Vue becoming popular. The pattern became the back end exposes a JSON API and a separate JavaScript app fetches that JSON and builds the entire page in the browser. That solved real problems for a lot of apps, but for a huge number of ordinary projects, dashboards, admin panels, CRUD

[00:30] tools, it also added a lot of overhead. You end up with more front end code and infrastructure with the browser taking on much more of the rendering and state management, plus a build pipeline just to display a list and handwritten fetch calls and DOM updates for things as simple as a delete button. HTMX is a reaction to that. The idea is, what if the server just keeps rendering HTML like it always did and the browser is only taught to swap in small pieces of that HTML instead of reloading the whole page. So, let's look at what that

[01:01] actually means. Say you want a button that, when clicked, loads a list of users onto the page. The traditional way to do this involves listening for the click, calling fetch, waiting on a JSON response, and manually turning that JSON into HTML. That's a lot of code for something this simple. With HTMX, you write a button with a few special attributes pointing at an empty container. No script tag, no event listener, no JSON parsing. And that's because the back end in this pattern doesn't return JSON at all. It returns

[01:33] the HTML fragment directly, the same way a server-rendered page always has. So, when the button is clicked, the server responds with something like a simple list of names already formatted as HTML and HTMX drops that straight into the page. Under the hood, HTMX is a small JavaScript library that scans the page for these special attributes and wires up the click, the request, and the swap for you. The same work you'd otherwise write by hand. Almost everything else in HTMX comes down to four attributes. The

[02:04] first is the request itself, which says what kind of request to send and where, a get, a post, a put, or a delete. The second says which element on the page receives the response using a normal CSS selector, the same way you'd target an element in a style sheet. The third says how that HTML actually gets inserted. Picture the target as a box. You can replace just what's inside the box and keep the box itself. That's the most common case. You can replace the box entirely, or you can drop new content just before it, just after it, or inside

[02:36] it, at the very top or very bottom. That last option is handy for things like a load more button where new items get appended instead of replacing what's already there. And the fourth attribute controls when the request actually fires. Buttons default to firing on click, but you can trigger on almost anything. Typing into a search box, for example, with a short delay so it doesn't fire on every keystroke. Forms work exactly the same way. Same attributes, just on a form tag instead of a button. Submitting sends the form data to the server in the background.

[03:07] And the response lands wherever you pointed it. No redirect, no full page refresh. Once those basics feel natural, there are a few small extras worth knowing. A confirmation prompt before a destructive action so a delete button can't be triggered by accident. A loading indicator that shows automatically while the request is in flight and hides once the response comes back. A way to disable a button the moment it's clicked so it can't be double-submitted. And polling for something that needs to refresh itself periodically. A notification count or a live dashboard where HTMX just keeps

[03:39] repeating the request on a timer and updating the page each time. So, does this replace React, Vue, or Angular? Not really. They solve different problems. Those frameworks are built for apps where a lot of state and logic needs to live in the browser. Drag and drop editors, offline apps, things that feel like desktop software. HTMX is built for the much more common case. The server already renders the page and you just need small dynamic touches. A table that loads on demand, a form that submits in place, a filter, a delete button, a

[04:11] dashboard widget that keeps itself current. Neither is automatically the right choice and it's completely normal to use HTMX alongside a bit of plain JavaScript where you need it. So, the attributes to remember are simple. What request to send, where the response should go, how it should be inserted, and when it should fire. The server keeps doing what it already knows how to do, render HTML, and HTMX's only job is to make the request, take whatever HTML comes back, and place it exactly where you told it to go.
