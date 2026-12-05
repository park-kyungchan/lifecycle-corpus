---
title: "Docker vs Podman Explained: Do We Still Need Docker?"
channel: "Cloud X Berry"
video_id: "Zvc5QkrWgAU"
url: "https://www.youtube.com/watch?v=Zvc5QkrWgAU"
upload_date: "2026-09-07"
duration: "5:00"
captions: "youtube-automatic"
track: "en-orig"
fetched: "2026-12-05 (yt-dlp 2026.11.23)"
text: "original captions, converted from WebVTT; not edited"
---
# Docker vs Podman Explained: Do We Still Need Docker?

[00:00] Docker already lets you build and run containers, so why did Podman need to exist? The answer isn't that Podman runs containers while Docker doesn't. Both do. The interesting difference is what's happening behind the command you type. Let's start with the problem both tools are trying to solve. Imagine you have a Linux server and you want to run several containers on it. Something needs to create those containers, start and stop them, manage images, networking, and storage, and respond when you run commands. Docker and Podman both solve this problem. The interesting difference

[00:30] is how they choose to manage those containers. With Docker engine, the Docker CLI talks to a long-running background process called the Docker daemon, or dockerd. When you run something like Docker run, the CLI sends the request to the daemon, and the daemon handles the work of creating and managing the container. So, you can think of the traditional Docker architecture as your command going to a central manager, and that manager handling the containers. Podman takes a different approach. It is daemonless. There isn't a single central Podman daemon that has to stay running for you

[01:00] to manage your containers. Instead, the Podman CLI can manage containers without relying on a single long-running daemon. That sounds like a small architectural difference, but it has important consequences, especially around security and how you operate containers. Let's say you're on a shared Linux server, and several developers need to run containers. You probably don't want every developer to have unnecessary privileges on the host machine just to start a container. This is where Podman's rootless approach becomes interesting. Podman is designed to let users run containers as a non-root user,

[01:32] which helps support a least privilege model. But, this does not mean Docker can only run containers as root. Docker also supports rootless mode, where both the Docker daemon and containers can run without root privileges. So, the important difference isn't Docker is root and Podman is not. The better way to think about it is that daemonless and rootless container workflows are fundamental to Podman's design, while Docker traditionally uses a daemon architecture, and also provides rootless mode as an option. Now, you might be thinking, if I already know Docker, do I have to relearn containers to use

[02:04] Podman? Usually, no. The basic command line experience is very familiar. You can build images, pull images, run containers, stop them, remove them, inspect them, and work with similar concepts. Podman even supports building container images and provides commands such as Podman run, Podman build, and Podman exec. There's another reason the transition can be relatively straightforward. Container images are designed around open standards. Podman works with OCI compatible container images, so the image format itself isn't

[02:34] tied to Docker. In practical terms, this means the same application image can often be used with either tool. Now, let's look at a real-world project. Imagine your application has a back end, a database, and a cache. You don't want to start and configure every container manually every time you work on the project. Docker Compose solves that by letting you describe the multi-container application in a compose file and manage those services together. Podman can also work with compose-based workflows, but this is an area where Docker has a very mature ecosystem and developer

[03:05] experience. So, if your team already has a large collection of Docker Compose projects, scripts, integrations, and tooling, that ecosystem can be an important reason to stay with Docker. Podman can also work with compose-based workflows through external compose providers such as Podman Compose. Podman also supports another concept called a pod. A pod lets you group multiple containers together so they can share certain resources, including a network namespace. This becomes especially interesting if you've worked with Kubernetes, because Kubernetes also uses

[03:36] the idea of pods to group containers. Podman isn't Kubernetes, but its pod model can make the concept easier to understand when you're working locally. Now, let's come back to the main question. When should you use Docker and when should you consider Podman? If your team already uses Docker, your project depends heavily on Docker's ecosystem, or you're learning containers for the first time, Docker is a very practical choice. You get a mature platform, familiar tooling, and a huge ecosystem around it. But suppose you're primarily working with Linux, and you specifically

[04:07] want a daemonless architecture, or a rootless first workflow. In that case, Podman becomes very interesting. It gives you a different way to manage containers while still keeping many of the concepts and workflows you're already familiar with. And that's the important thing to remember. Podman isn't trying to solve a completely different problem from Docker. Both are container engines designed to build and run containers. The biggest difference is the architecture behind them. Docker traditionally uses a central daemon to manage containers. Podman is daemonless, and was designed around rootless container workflows. So don't think of

[04:38] this as Docker versus Podman. One doesn't simply replace the other. Think of it as two tools solving the same container problem with different design choices. Docker gives you a mature ecosystem and familiar developer workflows. Podman gives you a daemonless approach with strong rootless support. Once you understand that architectural difference, the rest of the comparison becomes much easier to understand.
