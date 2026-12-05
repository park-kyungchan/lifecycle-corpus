---
title: "The Complete React 19 Guide for Developers"
channel: "Cloud X Berry"
video_id: "JTKHZeDqNCA"
url: "https://www.youtube.com/watch?v=JTKHZeDqNCA"
upload_date: "2026-11-15"
duration: "13:03"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# The Complete React 19 Guide for Developers

[00:00] React 19 changed how a lot of everyday React code is written. Parts of your app can now run on the server and forms need far less code. This video covers React 19 and its updates up to version 19.2. each change, you'll see the old way, what's new, and the one thing to watch out for. To follow this video, I highly recommend knowing components, props, state, and hooks like use state and use effect first. Most React apps are single page apps.

[00:31] The browser downloads the JavaScript once and React builds every screen in the browser. That makes moving between screens fast, but there's a cost. The browser has to download the code and run it before it can even fetch the data. Every library your browser code uses is added to the JavaScript bundle. That's the set of files each user downloads. And you can't put secrets like API keys in that code because anyone can read it. Server rendered websites avoid those problems because the server sends finished HTML.

[01:02] React 19 lets you mix both ways in one app. Let's start with how a component loads data today. You keep the data in state with use state. You fetch it inside use effect so it isn't fetched again on every re-render. And you show a loading message until it arrives. That's the code on the left of the screen. A server component is the code on the right. It runs on the server when someone asks for the page. It can be an async function, so it simply awaits the data. It can even read from the database

[01:33] directly. There's no use state and no use effect. It gets the data and returns the JSX. The browser gets the finished result, not the code, so your secrets and libraries stay on the server. To use server components, you need a framework that supports them. And next.js is the most common choice today. In the next.js app router, components are server components unless you say otherwise. Server components one big limit. They can't respond to the user.

[02:04] They have no click handlers, no state, and no effects. For anything interactive, you write a client component. You put it in its own file, and at the very top you write the text use client in quotes. Its code goes to the browser, so it works like any React component you already know. A server component can render a client component. That's how a server page shows a button. But anything a client component imports becomes client code too. So if a client component imports a

[02:34] server component, that component turns into client code. There's a way around that. You can pass a server component to a client component as its children. The client component only shows what it's given. It never imports it, so it stays a server component. A good habit is to keep most of the page on the server. Mark only the interactive parts with use client. Now what if a button needs to save something to the database? That code should stay on the server too. React 19 lets you write a function that

[03:05] runs on the server and call it from the browser. You put it in a file that starts with the text use server. React calls these server functions. When a form or an action uses one, people often call it a server action. Your client component calls it like a normal function. Behind it, the framework sends a request and runs the function on the server. After the data changes, the page should show it. But the page is made by server components, so the browser can't just set some state. Instead, the server function tells the

[03:37] framework the page is out of date. In next.js, you call a function named revalidate path. The framework runs the server components again and sends the browser a compact description of the result. That's called the RSC payload, short for React server components payload. React updates only the parts that changed. The page doesn't reload, and the browser keeps its state, like text typed into an input. Here's an important warning. A server function is a public address on your server. Anyone

[04:08] can call it, not only your button. So every server function needs three checks. Check who the user is, which is called authentication. Check that this user is allowed to do this action, like editing only their own comment. That's called authorization. And validate the input because a caller can send anything. Also keep React and your framework updated. In December 2025, React announced a critical flaw in server components. It's tracked as CVE 2025 55182

[04:41] and it's often called React to Shell. One crafted request to a server function endpoint could run an attacker's code on your server without any login. It affected the server packages in React 19.0, 19.1, and 19.2. The fixed versions are on screen. Frameworks like next.js ship their own fixes and more patches followed. So always move to the newest patch of your version. These features have costs. You need a framework and a server to run.

[05:12] For a small app, a browser-only app built with Vite is still a good choice. React 19 also adds a new API called use. You give it a promise, which is a value that arrives later, and use reads the result. While the promise is waiting, the component pauses. That's called suspending. A suspense component placed around it shows a fallback, like a loading message. This works well with server components. A server page starts a slow fetch but doesn't await it. It passes the unfinished promise to a client

[05:43] component as a prop, and that component calls use on it. So the rest of the page shows right away and the slow part appears when it's ready. There's one limit. Don't create the promise during a client component's render because every render would make a new one and fetch again. Pass it from a server component or use a library that caches it, like TanStack Query. Use can also read context the same way use context does. The difference is where you can call it. Unlike normal hooks use can go inside an

[06:14] if statement or a loop. a component can read context only on the path that needs it. The next four changes are all about forms. To see them let's use one simple form for posting a comment. It has a text box and a post button. The usual React way is controlled inputs. Each input is tied to state with an on change handler. On submit you call prevent default send the data then clear the state. With React 19 you pass a function to the forms action prop.

[06:45] React calls it when the form is submitted and hands it a form data object. That's a built-in browser object holding each value under its input's name. So to read the comment you call form data dot get with the name comment. There's no state for the inputs and no prevent default. When the function finishes without an error React clears the form for you. A function used like this is called an action. React runs it inside a transition which is an update React treats as less urgent. So the page keeps responding

[07:17] while it runs. An action can also be a server function so the form can post straight to your server. Most forms need two more things. They need to show an error when saving fails and disable the button while saving. That's what use action state is for. You give it your action function and a starting state like the current comments and no error. It gives back the current state an action for your form and a true or false value called is pending. Your action now gets the previous state as

[07:47] well as the form data. It saves the comment and returns the new state the old list plus the new comment. If saving fails it returns the old list with an error message. Your JSX shows that error and the button uses is pending to disable itself. Saving might take a second or two but most saves succeed so you can show the comment right away. That's what use optimistic does. You give it the real list and a small function that adds an item to it. It gives back an optimistic list and a function to call. In your

[08:18] action, you add the comment to the optimistic list first, then send it to the server. Your JSX shows the optimistic list. Here's what the user sees. They type a comment and click post. The comment appears in the list straight away. Many apps show it in a lighter color while it's still saving. A second later, the server answers and React goes back to the real list. If the save worked, the real list now has the comment, so it stays and looks normal. If the save failed, the real list never got it, so the comment disappears and

[08:51] you show an error message. Many teams put the submit button in its own component. Then it doesn't know if the form is saving. Use form status fixes that. You call it inside the button component and it tells you if the form around it is pending. It works however deep the button sits. Just call it in a component inside the form. It doesn't work in the component that renders the form. The next hook came in React 19.2 and it fixes a common problem with use effect. Let's say an effect connects to a chat room, so it depends on the room

[09:22] ID. That's right because a new room needs a new connection. When a message arrives, the effect also checks a setting, like whether sounds are on. So that setting has to go in the dependency list too. Now, every time the user changes the setting, the chat disconnects and connects again. Use effect event fixes this. You wrap the message handler with use effect event. That function always sees the latest props and state, but it isn't a dependency. The effect calls it when a message arrives. Now, only the room ID

[09:54] is in the list, so the chat reconnects only when the room changes. So the effect sets up and cleans up. The effect event holds logic that needs the latest values, but shouldn't restart anything. React 19.2 also added the activity component. Say a user types into a box on one tab, switches tabs, then comes back. The text is gone. That's how conditional rendering works. When the condition turns false, React removes the component and its state goes with it.

[10:24] With activity, you wrap each tab and set its mode to visible or hidden. When it's hidden, React hides it with CSS but keeps its state. So the typed text is still there when the user comes back. Effects are different though. Hidden content has its effects cleaned up and they run again when it's shown. React 19 also handles the tags that belong in the page's head. You can now write title and meta tags inside any component and React moves them into the head. Style sheets work the same way.

[10:55] A component can render a link tag for its own CSS. React moves it into the head and loads it only once, even if the component appears many times. You also give it a precedence prop, a name like default or high. React uses it to group and order style sheets. It also waits for the style sheet to load before showing the component so users don't see unstyled content. Async scripts also load only once, however many components render them. And new functions like preload let you

[11:26] start downloading an image or script before it's needed. Two smaller changes save you some typing. Before React 19, passing a ref to your own component needed a wrapper called forward ref. Now ref is just a normal prop. React plans to deprecate forward ref later. And for context, you no longer need dot provider. You render the context itself as the provider. The old way still works for now. One related tool isn't part of React 19 itself.

[11:56] The React compiler had its first stable release in October 2025. It's a build tool that adds memoization for you, which means reusing earlier results. So you'll write use memo and use callback less often. They don't go away though. You can still use them when you need exact control over when a value is worked out again. So, that's what's new. Server components load data on the server and client components handle what the user clicks. Server functions let the browser run code on the server. So, check the user,

[12:29] their permissions, and the input in everyone. Use reads promises and context. Forms now take an action. Then use action state, use optimistic, and use form status handle errors, instant updates, and loading. Use effect event stops effects from restarting when they shouldn't. Activity keeps hidden content state and head tags, style sheets, and scripts can now live inside your components. Most of these changes share one goal. You write less code for

[13:00] loading and saving and React does more for you.
