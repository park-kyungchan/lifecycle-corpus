---
title: "Documentation | Language-agnostic features > Develop functions from the command line"
source_url: "https://www.palantir.com/docs/foundry/functions/rune-cli/"
publisher: "Palantir (Foundry documentation)"
date_published: "not shown on the page"
date_copied: "2026-12-19"
note: "The body is the page's own Markdown as the publisher serves it, nothing rewritten."
---
# Develop functions from the command line

`./rune` is a command line tool, included in your functions repository, that lets you run common functions development workflows from a terminal. For example, you can prepare your development environment, generate local Ontology SDKs, live preview functions without publishing them, and release new function versions. You can use `./rune` from the terminal of a [VS Code workspace](/docs/foundry/vs-code/overview/) or on your local machine. This page describes the main workflows; to view every command and option, run `./rune --help` or `./rune <command> --help`.

`./rune` supports TypeScript v1, TypeScript v2, and Python functions repositories. The following table shows which commands are available for each language:

| Command | TypeScript v1 | TypeScript v2 | Python |
|---------|---------------|---------------|--------|
| `env prepare` | No | Yes | Yes |
| `sdk generate`, `sdk find` | No | Yes | Yes |
| `discover` | Yes | Yes | Yes |
| `execute` | Yes | Yes | Yes |
| `release` | Yes | Yes | Yes |
| `auth refresh` | Yes | Yes | Yes |

## Install the command line tool

If `./rune` is missing from the root of your repository, install it by running the following command from the repository root:

```bash
.palantir-scripts/install-rune
```

To confirm that `./rune` is installed, run `./rune --help`.

## Authentication

`./rune` uses the credentials of the environment in which it runs. In VS Code workspaces, no additional setup is required. On your local machine, `./rune` uses the token in your repository's Git remote URL. This token is included in the URL that you copy from the **Work locally** dialog when you clone the repository.

When the token in your Git remote expires, refresh it with the following command:

```bash
./rune auth refresh
```

This command opens an authorization page in your browser. Select **Authorize** to issue a new token, and `./rune` updates the Git remote of your repository. If the browser does not open automatically, open the URL printed in your terminal. The `auth refresh` command is only available when you run `./rune` on your local machine.

## Prepare your environment

In a TypeScript v2 or Python repository, prepare your environment before you discover or execute functions:

```bash
./rune env prepare
```

This command downloads the language runtime and tooling your repository requires, installs your dependencies, and regenerates your [local Ontology SDK](/docs/foundry/functions/local-sdks/) if your repository uses one. Run `env prepare` again after you change your dependencies or resource imports.

## Manage a local Ontology SDK

Use `sdk generate` to generate or regenerate the local Ontology SDK from your resource imports, and `sdk find` to print the local SDK packages that exist in your repository. Review [local Ontology SDKs](/docs/foundry/functions/local-sdks/) for more information.

## Discover functions

Before you run a function, discover the functions in your repository:

```bash
./rune discover
```

This command prints the specifications of every function in your repository, including their inputs and outputs, and saves them to `.rune/discovered_functions.json` in the root of your repository. The `execute` command reads function specifications from this file.

Run `discover` again whenever you add a function or change a function's signature, such as renaming an input or changing an input type. Otherwise, `execute` uses the outdated specification.

## Execute functions

The `execute` command live previews a function from your repository. Provide the function name and its inputs as a JSON object, and `./rune` prints the result:

```bash
./rune execute --name myFunction --parameters '{"greeting": "hello", "count": 42}'
```

The format of the function name depends on the language of your repository:

* **TypeScript v2:** The function name, such as `myFunction`
* **Python:** `<module_name>.<function_name>`, such as `my_module.my_function`
* **TypeScript v1:** `<ClassName>.<methodName>`, such as `MyFunctions.myMethod`

`./rune` converts each input to the type declared in the function's signature. To view the JSON format for each input type, run `./rune --help`.

## Release a function version

To release a new version of your functions, commit and push your changes to your repository in Foundry, then run the following command:

```bash
./rune release --version 1.2.3
```

`./rune` creates a tag for your current `HEAD` commit through Foundry, which triggers a release build. `./rune` does not push commits or wait for the release build to finish.
