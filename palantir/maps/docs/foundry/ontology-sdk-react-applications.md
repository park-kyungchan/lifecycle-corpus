Rendered by `python3 -I -B ci/check_palantir.py --render` from palantir/index/manifest.jsonl and the copies under palantir/docs/foundry/; do not edit it by hand.

# Docs map: foundry/ontology-sdk-react-applications

One line a copy: path, title, copy date, length; then its level-2 headings as `line heading` and its level-3 headings as `line › heading`. A section runs from its heading's line to the line before the next heading. Read only those lines (`sed -n 'a,bp' path`) and cite `path:a-b`; a copy marked "same body as" is cited by the copy it names.

- palantir/docs/foundry/ontology-sdk-react-applications/advanced-todo-application-architecture.md · Documentation | Tutorial: Advanced to-do application > Architecture and configuration · copied 2026-12-05 · 385 lines
  - 38 Getting started · 46 Application architecture · 57 › React routing · 96 › OAuth and OSDK client configuration · 164 Application configuration · 168 › Environment files · 176 › Meta tag configuration in `index.html` · 194 › Key configuration variables · 204 › Development vs. production configuration · 239 Key OSDK functions · 241 › 1. Interfaces and polymorphic task types
  - 259 › 2. Media content (media sets) · 280 › 3. Runtime-derived properties · 309 › 4. Metadata-driven interface · 327 › 5. Real-time data with subscriptions · 350 › 6. Efficient user data handling · 379 Learn more
- palantir/docs/foundry/ontology-sdk-react-applications/advanced-todo-application-overview.md · Documentation | Tutorial: Advanced to-do application > Build an advanced to-do application with OSDK · copied 2026-12-05 · 32 lines
- palantir/docs/foundry/ontology-sdk-react-applications/development.md · Documentation | OSDK React applications > Development environment · copied 2026-12-05 · 142 lines
  - 13 Get started · 25 Development lifecycle · 31 › Edit · 39 › Deploy · 56 Content Security Policy · 72 Development tips · 74 › To Do application tutorial · 80 › Progressive Web Application (PWA) · 88 › Zen mode · 94 › Local development · 105 › PR preview \[Beta]
- palantir/docs/foundry/ontology-sdk-react-applications/osdk-react-components.md · Documentation | OSDK React libraries > OSDK React components · copied 2026-12-05 · 26 lines
  - 15 Available building blocks · 24 Explore the components
- palantir/docs/foundry/ontology-sdk-react-applications/osdk-react.md · Documentation | OSDK React libraries > OSDK React · copied 2026-12-05 · 59 lines
  - 15 Capabilities · 25 Example
- palantir/docs/foundry/ontology-sdk-react-applications/overview.md · Documentation | OSDK React applications > Overview · copied 2026-12-05 · 61 lines
  - 19 Development tools · 27 OSDK documentation · 36 › OSDK React libraries · 43 Examples and additional resources · 59 › Advanced examples
- palantir/docs/foundry/ontology-sdk-react-applications/troubleshooting.md · Documentation | OSDK React applications > Troubleshooting · copied 2026-12-05 · 47 lines
  - 13 Workspace errors · 20 npm troubleshooting steps · 27 › `NPM MODULE_NOT_FOUND` error: Adding new dependencies
- palantir/docs/foundry/ontology-sdk-react-applications/useadmin-hook.md · Documentation | Tutorial: Advanced to-do application > UseAdmin hook · copied 2026-12-05 · 285 lines
  - 17 Key functions · 27 `useAdmin` structure · 29 › Interface definition · 43 › Data fetching · 69 › CRUD operations · 81 › Return value · 97 Implementation · 99 › Cache-first data fetching strategy · 140 › Blob URL creation pattern · 160 External packages · 164 › @osdk/react (useOsdkClient) · 174 › @osdk/foundry.admin · 184 › SWR: useSWR, mutate, useSWRConfig · 195 Usage example
  - 276 Edge cases and limitations
- palantir/docs/foundry/ontology-sdk-react-applications/useadmin-tsx.md · Documentation | Tutorial: Advanced to-do application > UseAdmin reference · copied 2026-12-05 · 105 lines
- palantir/docs/foundry/ontology-sdk-react-applications/usecodingtask-hook.md · Documentation | Tutorial: Advanced to-do application > UseCodingTask hook · copied 2026-12-05 · 243 lines
  - 17 Key functions · 27 `useCodingTask` structure · 29 › Interface definition · 41 › Data fetching · 71 › Metadata access · 88 › Return value · 104 Implementation · 106 › Object type pivoting with $as · 122 › Memoization with useCallback · 143 External packages · 147 › @osdk/client and @osdk/react · 157 › @advanced-to-do-application/sdk · 167 › @osdk/foundry.admin · 176 › useSWR
  - 187 Usage example · 233 Edge cases and limitations
- palantir/docs/foundry/ontology-sdk-react-applications/usecodingtask-tsx.md · Documentation | Tutorial: Advanced to-do application > UseCodingTask reference · copied 2026-12-05 · 92 lines
- palantir/docs/foundry/ontology-sdk-react-applications/uselearningtask-hook.md · Documentation | Tutorial: Advanced to-do application > UseLearningTask hook · copied 2026-12-05 · 300 lines
  - 17 Key functions · 27 `useLearningTask` structure · 29 › Interface definition · 43 › Data fetching · 65 › Media type detection · 82 › Return value · 96 Implementation · 98 › Media type enumeration · 114 › Result type pattern · 135 › Blob URL management · 152 External packages · 156 › useSWR · 167 › @osdk/client & @osdk/react · 178 › @advanced-to-do-application/sdk · 188 › @osdk/foundry.admin
  - 197 Usage example · 290 Edge cases and limitations
- palantir/docs/foundry/ontology-sdk-react-applications/uselearningtask-tsx.md · Documentation | Tutorial: Advanced to-do application > UseLearningTask reference · copied 2026-12-05 · 140 lines
- palantir/docs/foundry/ontology-sdk-react-applications/useprojects-hook.md · Documentation | Tutorial: Advanced to-do application > UseProjects hook · copied 2026-12-05 · 299 lines
  - 17 Key functions · 27 `useProjects` structure · 29 › Interface definition · 46 › Data fetching · 76 › SWR configuration · 92 › Return value · 105 Implementation · 107 › Runtime-derived properties · 156 › Constants for status enumerations · 175 External packages · 179 › @advanced-to-do-application/sdk · 189 › @osdk/client & @osdk/react · 200 › useSWR · 211 Usage example
  - 267 Edge cases and limitations · 279 Data flow
- palantir/docs/foundry/ontology-sdk-react-applications/useprojects-tsx.md · Documentation | Tutorial: Advanced to-do application > UseProjects reference · copied 2026-12-05 · 108 lines
- palantir/docs/foundry/ontology-sdk-react-applications/usetasks-hook.md · Documentation | Tutorial: Advanced to-do application > UseTasks hook · copied 2026-12-05 · 511 lines
  - 17 Key functions · 28 `useTasks` structure · 30 › Interface definition · 46 › Data fetching · 88 › Metadata handling · 101 › Real-time update management · 137 › Return value · 159 Implementation · 161 › OSDK query building pattern · 184 › Batch user data fetching · 206 › Real-time data subscription · 250 External packages · 254 › useSWR · 265 › @osdk/react
  - 275 › @advanced-to-do-application/sdk · 286 › @osdk/api · 294 › @osdk/foundry.admin · 303 › lodash · 314 Usage example · 500 Edge cases and limitations
- palantir/docs/foundry/ontology-sdk-react-applications/usetasks-tsx.md · Documentation | Tutorial: Advanced to-do application > UseTasks reference · copied 2026-12-05 · 154 lines
