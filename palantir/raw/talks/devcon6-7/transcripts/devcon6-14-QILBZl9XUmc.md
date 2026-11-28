# Feature Release: Code Execution for AIP Agents | DevCon 6

- **Event**: `devcon6` (#14)
- **URL**: https://www.youtube.com/watch?v=QILBZl9XUmc
- **Duration**: `1:03` (`63`s)
- **Model**: `gemini-3.8-flash` (Vertex AI, `chunks=1`, `input_tokens=5821`, `output_tokens=264`)

---

- [00:00] Hi, I'm Krish from the Agent Infra team, and I'll be showing the agentic code execution infra. It's basically a sandbox that spins up where agents can run code and iterate on files to analyze data and execute complex workflows. As we started building this on Chatbot Studio, we noticed that nearly every agent on platform needed this. So instead of having each builder worrying about security, scalability, and execution, we decided to build this as one shared infra. Yeah, so let's see how it's used today. You can see agents in first-class apps, like AIP Analyst, already using code execution to analyze data with SQL and Python to generate charts with Matplotlib and NumPy. You can also use code execution in your no-code workflows today with Chatbot Studio. We built an agent which can interact with the file system to analyze our quarterly earnings and synthesize a PowerPoint with pptx and PDF parsing. We also built an SDK for your pro-code workflows. This agent uses code execution to clean up this large and messy data set. And soon, you will be able to create on your own environments with whatever libraries you want in your own OSDK. Please try it out and let us know what you build. Thank you.
