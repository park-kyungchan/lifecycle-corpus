---
title: "Spec-Driven Development (SDD) Explained: STOP Vibe Coding (video transcript, twelve chapters; supplied title: Is vibe coding dead?)"
source_url: "https://youtu.be/4uPU1Q5hlFA"
publisher: "Cloud X Berry (YouTube channel TheCloudXBerry); transcript supplied by the user, prepared with a notebook tool"
supplied_by: "the user"
date_published: "2026-11-16 (2026-11-16T12:45:14+00:00 in the channel RSS feed, fetched 2026-11-20)"
date_copied: "2026-11-16"
raw_source: "sources/spec-driven-development/01-youtube-4uPU1Q5hlFA-transcript.user.md"
note: "The twelve chapters with their timestamps and text unchanged, from the raw file. Removed: the notebook tool's first line (a Korean sentence introducing the re-listing) and its last line (a Korean offer to write a translation or checklist), and the horizontal rules around them. The text is automatic speech recognition: where it misspelt a name, the right name follows in square brackets; no other word is changed, so lower-case 'ai', 'specdriven', 'cross-sight scripting' and 'pageionation' stand as recognised. This is a user-supplied secondary record of a video, not a publisher's document; the figures it quotes are checked against the publishers' pages in 02, 05, 06, 07 and 08."
---

### **0:00 Is vibe coding dead?**
> "is vibe coding dead that's the question behind the growing conversation about specdriven development ai can turn a prompt into code faster than ever but a fast first draft doesn't automatically become software a team can trust maintain and ship when requirements are unclear the AI has to guess and those guesses can lead to bugs security gaps and costly rework specdriven development changes the order first make the requirements constraints and edge cases clear then let the AI plan and build against them vibe coding still has its place in quick experiments and prototypes but for software meant to last teams are asking for more than vibes let's look at why"

---

### **0:45 What vibe coding is good at**
> "first let's understand what vibe coding is good at and where it runs into trouble vibe coding describes a loose conversational way of building software with AI you describe an idea let the AI generate code try the result and ask for changes until it feels right it lowers the barrier to creating something you can see and test even if you aren't an experienced programmer that is genuinely useful a founder can test an idea before investing in a full product a developer can explore a new library someone with a repetitive task can build a small script and see whether it saves time when the project is disposable and the risks are low stopping to write a formal document may cost more time than it saves"

---

### **1:41 When one fix breaks another screen**
> "the trouble begins when the prototype becomes the product that happens all the time a demo gets shared people start relying on it and new features are added to code that was never designed to support them each new request can send the AI back through the codebase where it may make a change that fixes one screen but breaks another the AI is not deliberately ignoring the future it simply doesn't know the decisions the team hasn't made yet should filters be sharable through the URL should they work with browser history what happens if there are no matching products should filtering happen in the browser or on the server if the prompt leaves these questions unanswered the AI has to guess"

---

### **2:30 What a 2025 security study found**
> "next let's look at why fast code still needs careful review there are two different promises people sometimes combine ai can produce code quickly and AI makes software development faster the first can be true while the second depends on the task the developer and the amount of review required for example a 2025 Veraricode [Veracode] study tested more than 100 language models on 80 security focused coding tasks in that particular evaluation about 45% of the tasks resulted in generated code with a detectable security flaw from the OASP [OWASP] top 10 on tasks involving cross-sight scripting the models failed to defend against it in 86% of relevant cases that does not mean 45% of all AI written code in real products is vulnerable the study used a specific set of tasks and security checks but it does show why it runs is not the same as it is safe a feature may look correct in the browser and still mishandle user input expose data or create a weakness an attacker can exploit"

---

### **3:17 The productivity study that surprised everyone**
> "productivity is also more complicated than watching code appear on the screen in a 2025 controlled study by MER [METR] 16 experienced open-source developers worked on 246 real tasks in projects they knew well with the early 2025 AI tools used in that study developers took 19% longer on average even though afterward they estimated that AI had made them 20% faster that result shouldn't be treated as a verdict on every developer or every AI tool it was a small study of particular tools people and projects metr's later research found signs that newer tools may speed up some work but the follow-up data was too affected by selection and measurement problems to give a reliable estimate the useful lesson is not AI always slows developers down it's that speed is hard to judge by intuition alone ai can save time writing a first draft while adding time to clarifying requirements checking the code fixing regressions or explaining the project again in the next session"

---

### **4:22 What spec-driven development actually means**
> "so what does specdriven development mean specdriven development changes the order of work instead of asking the AI to begin coding from a short request you first describe what the feature must do then you decide how it should fit into the system break the work into reviewable pieces and let the AI implement those pieces against the plan a spec is not a huge technical document that nobody reads it can be a concise set of decisions who the feature is for what behavior users should see what limits it must respect and what counts as success think of it as a shared brief between the product owner the developer and the coding agent it gives everyone the same reference point when a requirement changes the team can update the brief and see which decisions or tasks need to change with it the spec does not replace the code and it cannot guarantee that the implementation is correct it records the intended behavior so that humans and AI have something concrete to build and check against"

---

### **5:23 The four steps, worked on a real feature**
> "let's follow the four steps using a product filter first comes specify we describe the feature in plain language shoppers should be able to filter the products on the shop page by category price range and whether an item is in stock the filters should work well on mobile the selected options should appear in the page address so shoppers can share a filtered link if there are no matching products the page should explain that and offer a way to reset the filters notice how this is already more useful than make a product filter it says who uses the feature which controls it needs and how to handle a couple of important cases next comes plan the team decides how the feature fits into the application where does the product data come from should the server apply the filters or should the browser filter data it already has how should this interact with pageionation what happens when a shopper opens a link with an invalid price range the agent can help propose a design but the team still needs to review it this is where existing project rules matter if the product catalog already has a data service or a preferred way to handle URLs the implementation should follow it rather than inventing a second approach"

---

### **6:34 Tasks, implementation and review**
> "then comes tasks instead of asking the agent to change the whole shop at once break the feature into steps define the filter behavior connect it to the product data keep the URL in sync add the empty results state and test mobile behavior each step has a result that someone can inspect before the agent moves on finally comes implement the agent works through the tasks and the developer reviews the changes as they arrive does choosing a category actually filter the products does the selected filter stay in the address does the browser's back button restore the previous selection does a bad URL produce a useful default instead of a broken page tests and security checks provide additional evidence that the feature works the spec makes the AI's job clearer but the team still verifies the result a detailed plan can prevent avoidable guesses it cannot make a mistaken implementation impossible"

---

### **7:40 The tools: Kiro, Spec Kit, instruction files**
> "now let's see how this idea is showing up in AI coding tools the underlying practice is not new engineers have written requirements and design documents for decades what's changing is that these documents can now guide an AI agent directly some tools organize the work into artifacts for requirements design and tasks kira [Kiro] for example can guide a feature through those stages and produce documents the team can review before implementation github spec kit offers a structured workflow that moves from specifying an idea to planning creating tasks implementing and checking what remains repository instruction files such as agents.md or claude.md can give coding agents lasting context about a project's conventions and expectations the important change isn't the name of a tool or the number of files it creates it's the move from treating each prompt as a one-time instruction to giving the agent context that survives across steps and sessions a good workflow lets the team pause between stages review the requirements before design review the design before implementation review the code before it reaches users the agent can produce each draft but the team decides whether it matches the actual need"

---

### **8:46 Do you need a spec for everything?**
> "but should you write a spec for everything no the right amount of structure depends on what you're building and what happens if it goes wrong if you're exploring a weekend idea testing a visual concept or writing a throwaway utility a conversational prompt may be all you need the goal is to learn quickly and the cost of replacing the experiment is low if the feature touches payments private data security important business rules or a codebase that many people depend on it deserves more care that doesn't necessarily mean writing a 30-page document it means making the important behavior explicit before the AI starts changing the system a useful spec answers a few practical questions who is this for what should happen in the normal case what should happen when the input is missing or invalid what constraints must be respected what is deliberately out of scope how will we test whether the feature is complete"

---

### **9:49 Making "done" something you can check**
> "that last question is especially valuable the page looks right is a weak completion rule the filter updates the results remains in the URL survives a refresh works with browser history and has a clear empty state gives the developer and the AI something they can actually verify and this brings us to the skill that matters most in AI assisted development"

---

### **10:45 The skill that matters most**
> "when AI can produce a lot of code quickly typing becomes less of the bottleneck the harder work is deciding what should be built understanding the existing system identifying the cases that matter and checking that the result behaves safely that means the strongest AI assisted developers aren't simply the people who write the longest prompts they are the people who can make fuzzy goals precise spot the assumptions hidden inside a request and tell the difference between code that merely runs and software that meets the need so vibe coding isn't disappearing it remains a powerful way to explore an idea and get to a first draft but when that draft becomes a product the team needs a stronger bridge between intention and implementation a clear spec provides that bridge the next time you ask an AI to build a feature don't start by asking only what should it create ask who is it for what should happen in the edge cases what must it not change how will we know it works the AI can help write the code your clarity is what gives that code"

