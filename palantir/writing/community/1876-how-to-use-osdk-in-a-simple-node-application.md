---
title: "How to use OSDK in a simple Node Application?"
source_url: "https://community.palantir.com/t/1876"
publisher: "Palantir Community (community.palantir.com)"
kind: "community"
date_published: "2024-11-14"
date_copied: "2026-12-05"
content_type: "discourse-json cooked -> markdown"
raw_sha256: "4c296c5ee1597a2f8f391d0215faf5b70aa1e50ebe0a8cfddfb12a9e6ca33923"
extractor: "tools/pages.py community 9afafbfb652c497286dac23b8df0b9be46d49fa19eb58593f79ff0f66d17f5cf"
authenticity: "discourse OP primary_group_name=Palantirians flair_name=Palantirians admin=False moderator=True"
use_restriction: "none"
notes: "Rendered mode=staff (5 of 9 regular posts); usernames omitted."
---
# How to use OSDK in a simple Node Application?

---

<!-- post 1 group=Palantirians admin=False moderator=True created=2024-11-14T17:05:38.808Z updated=2024-11-14T17:05:38.808Z -->

I created an OSDK out of my ontology, and I want to do a simple hello-world

Steps followed:

- `npm init -y`

- `npm i typescript`

- `npx tsc --init`

However, after copy pasting the example documentation in Developer Console, I get:

`No "exports" main defined in [...]@osdk/client/package.json`.

Is there something I’m doing wrong ? What configuration changes do I need to perform so that OSDK v2 is working for a simple hello world following the docs provided ?

---

<!-- post 3 group=Palantirians admin=False moderator=False created=2024-11-18T14:30:37.496Z updated=2024-11-18T14:30:37.496Z -->

I am guessing this has to do with you tsconfig file. Try bootstrap the app based on the `@osdk/create-app` command in Dev console and compare your config.

---

<!-- post 5 group=Palantirians admin=False moderator=False created=2024-11-18T18:44:24.252Z updated=2024-11-18T18:44:24.252Z -->

here is what I use:

```
{
  "compilerOptions": {
    "target": "ES2020",
    "useDefineForClassFields": true,
    "lib": ["ES2020", "DOM", "DOM.Iterable"],
    "module": "ESNext",
    "skipLibCheck": true,

    /* Bundler mode */
    "moduleResolution": "bundler",
    "allowImportingTsExtensions": true,
    "resolveJsonModule": true,
    "isolatedModules": true,
    "noEmit": true,
    "jsx": "react-jsx",

    /* Linting */
    "strict": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "noFallthroughCasesInSwitch": true
  },
  "include": ["src"],
  "references": [{ "path": "./tsconfig.node.json" }]
}

```

and

```
{
  "compilerOptions": {
    "composite": true,
    "skipLibCheck": true,
    "module": "ESNext",
    "moduleResolution": "bundler",
    "allowSyntheticDefaultImports": true
  },
  "include": ["vite.config.ts"]
}

```

vite config is basic:

```
import react from "@vitejs/plugin-react";
import { defineConfig } from "vite";

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  base:
    process.env.NODE_ENV === "development"
      ? process.env.DEV_SERVER_BASE_PATH
      : undefined,
  server: {
    port: Number(process.env.DEV_SERVER_PORT ?? 8080),
    host: process.env.DEV_SERVER_HOST,
  },
});

```

---

<!-- post 7 group=Palantirians admin=False moderator=False created=2024-11-19T15:16:50.081Z updated=2024-11-19T15:16:50.081Z -->

I think you asked this [here](https://community.palantir.com/t/tsconfig-for-osdk/1926).

Express is just a library for doing web-server stuff in nodejs so the basic config should be fine assuming you are using the latest ts version and basic config but we will get you an answer shortly.

---

<!-- post 9 group=Palantirians admin=False moderator=True created=2025-01-07T11:52:44.010Z updated=2025-01-07T11:58:40.523Z -->

So the steps I followed:

- `npm init -y`

- `npm i typescript`

- `npx tsc --init`

Follow the steps on the Developer console

- `node --version`

with a potential upgrade of node:

- `nvm install node`

- `nvm use node`

Create the npmrc file for the repository

- `touch .npmrc`

- `nano .npmrc` and drop the snippet from developer console

- Trigger the installation of the SDK `npm install @my-osdk-app/sdk@^0.1.0 @osdk/client@^2.0.9 @osdk/oauth@^1.0.0`

- Generate a 2.0 SDK version + install the new version `@my-osdk-app/sdk@^0.2.0 `

- Add the hello world example code generated in Developer Console in my TS file.

- Add a few scripts

```
  "scripts": {
    "build": "tsc",
    "start": "node dist/index.js",
    "dev": "node --loader ts-node/esm src/index.ts"
  },

```

so that one can run `npm run build` or `npm run dev`

It seems that by default, a CommonJS package is created, which is not supported with OSDK.

Hence you need to change it for an ES Module.

The main trick for me has been to change the values in `tsconfig.json` to:

```
{
  "compilerOptions": {
    "target": "ES2020",
    "module": "ES2020",
    "moduleResolution": "node",
    "esModuleInterop": true,
    "outDir": "./dist",
    "rootDir": "./src",
    "strict": true
  },
  "include": ["src/**/*"]
}

```

And to add ` "type": "module"` in `package.json`:

```
{
  "name": "tmp_osdk_app_test",
...
  "scripts": {
    "build": "tsc",
...
  },
...
  "type": "module"
}

```

Running  `npm run dev`"

```
(some warnings)
[
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {},
  Object <Object <[Object: null prototype] {}>> {}
]

```
