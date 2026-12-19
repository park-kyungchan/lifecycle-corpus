---
title: "API Security Laws of Senior Backend Developer"
channel: "Cloud X Berry"
video_id: "NWOsfd8pnQY"
url: "https://www.youtube.com/watch?v=NWOsfd8pnQY"
upload_date: "2026-12-13"
duration: "29:00"
captions: "gemini-vertex"
track: "en"
fetched: "2026-12-19 (ap-yt-transcribe gemini-3-flash-preview)"
text: "multimodal audio and visual slides transcribed via Vertex AI Gemini"
prompt_version: "ap-yt-transcribe-v1"
fps: "0.2"
resolution: "medium"
chunk_seconds: "1740"
covered_seconds: "1740"
---

# API Security Laws of Senior Backend Developer

## Transcript (Audio + Visual Slides)

## Intro
[00:00] Every time an application sends a request to a protected API, the server needs to answer two questions: Who or what is making this request? And what is this caller allowed to do?

[VISUAL @ 00:00]
Slide: Two questions per request
Diagram:
- Smartphone (cxbacademy.com) -> GET /orders/8812
- Header: Authorization: Bearer eyJhbGciOi...
- -> [Protected API Icon]
- Box: TWO QUESTIONS
  - [User Icon] Who is making this request?
  - [Lock Icon] What is this caller allowed to do?

[00:13] Those questions sound similar, but they are different. Authentication checks the identity of the caller. Authorization checks the caller's permissions. A request can come from a correctly identified user and still be denied because that user is not allowed to access the requested data.

[VISUAL @ 00:13]
Slide: Identity and permissions
Diagram:
- GET /orders/8812 -> [AUTHENTICATION: Identity (Who are you?)] -> [AUTHORIZATION: Permissions (orders:read)] -> [Protected API Icon]

[VISUAL @ 00:23]
Slide: Identified, still denied
Diagram:
- Maya [User Photo] -> GET /orders/9055 -> [CXB CART API]
- API Logic: sub: maya (Identified)
- API Logic: owner == maya (False) -> Denied

[00:31] There isn't one universal list of API authentication types. The ecosystem includes credentials, protocols, token formats, and ways of proving that a request came from a particular client. Some names that are often grouped together, such as OAuth, JWT, and API keys, solve different parts of the problem.

[VISUAL @ 00:31]
Slide: An authentication ecosystem
Diagram:
- Center: [Lock Icon] API authentication
- Top Left: Credentials (cxb_live_4f9a2c7e81d3)
- Top Right: Protocols [Smartphone/Server Icon]
- Bottom Left: Token formats (eyJhbGciOi...)
- Bottom Right: Ways of proving (client: cxb-web)

[VISUAL @ 00:44]
Slide: Grouped names, different parts
Box: Often grouped together
- OAuth Icon
- JWT Icon

[00:52] So, in this video, we'll build a clear map of the major methods. For each one, we'll cover how it works, where it fits, its advantages and disadvantages, and a practical example. We'll also see why many production systems combine methods instead of relying on just one.

[VISUAL @ 00:52]
Slide: A map of major methods
Left Box: MAJOR METHODS (Icons for Key, Lock, Cookie, Token, Code, OAuth, OIDC, Signature, Certificate, DPoP, SAML, Webhook)
Right Box: FOR EACH ONE
- [Gear Icon] How it works
- [Target Icon] Where it fits
- [Scales Icon] Advantages and disadvantages
- [Example Icon] A practical example

[01:09] Before we begin, one rule applies to almost every method: use HTTPS. HTTPS protects data as it travels between the client and the server. It does not decide who is allowed to use an API, but without it, credentials may be exposed while in transit.

[VISUAL @ 01:09]
Slide: One rule: use HTTPS
Diagram:
- Smartphone -> [Lock Icon] https://api.cxbcart.com -> [Protected API Icon]
- Encrypted data: Xq7f 9Lw2 Ab0R zK4n Vt8e
- Question: Who is allowed?

[01:28] Before we continue with the video, a quick note. CxB Academy is our learning platform for tech professionals, with expert-curated ebooks, interview guides, full courses, and practical resources to help you grow your career. If you're preparing for interviews or building your skills, explore CxB Academy using the link in the description or pinned comment. Now, let's get back to it.

## API Keys
[01:50] First, let's look at API keys. An API key is a string issued to an application or project and sent with API requests. The API provider uses it to recognize the calling application, apply usage limits, track billing, or decide whether the request can reach a particular API.

[VISUAL @ 01:50]
Slide: An API key is a string
Example: cxb_live_4f9a2c7e81d3
Diagram:
- [Application/Project Icon] -> GET /products/2041
- Header: X-API-Key: cxb_live_4f9a2c7e81d3

[VISUAL @ 02:00]
Slide: How providers use the key
Diagram:
- API PROVIDER CONSOLE
- Key -> [Application Icon] Application: CxB Cart
- Key -> [Usage Bar] Usage limits
- Key -> [Billing Icon] Billing: Invoice: CxB Cart
- Key -> [API Access List] API access: Products API (Yes), Admin API (No)

[02:10] A familiar example is a mapping service that gives a website an API key to load map data. The provider may use the key to count usage and apply restrictions, such as which website domains can use it.

[VISUAL @ 02:10]
Slide: A key to load map data
Diagram:
- Browser (cxbcart.com/stores) <-> Mapping service
- Key: cxb_pk_7d21b9e0
- Usage graph shown.

[02:22] API keys are popular because they are simple to issue and simple to use. They work well when a service needs to identify an application, monitor its usage, or apply basic quotas. They can also be useful for low-risk APIs that return public information.

[VISUAL @ 02:22]
Slide: Why API keys are popular
Code:
```bash
$ curl -H "X-API-Key: cxb_live_4f9a..." \
  https://api.cxbcart.com/products
```
Diagram:
- app: cxb-web
- Usage bar
- Quota bar

[02:38] But an API key usually does not identify the individual person using the application. If a website has one key shared by every visitor, the service can see which key made the request, but it may not know which visitor initiated it. An API key by itself also does not necessarily provide fine-grained user permissions.

[VISUAL @ 02:38]
Slide: One key, unknown visitor
Diagram:
- 3 Users -> Website -> [Key: cxb_pk_7d21b9e0] -> API request log
- Log: key=cxb_pk_7d21b9e0 (Same for all)

[VISUAL @ 02:52]
Slide: No fine-grained permissions
Table:
- User | products:read | orders:read | orders:write
- Maya | [Key Icon] | [Key Icon] | [Warning Icon]
- Leo  | [Key Icon] | [Key Icon] | [Warning Icon]
- Ana  | [Key Icon] | [Key Icon] | [Warning Icon]
(Key provides same access for all)

[02:59] There is another important distinction. Some keys are designed to be visible in browser code, while others are secrets that must stay on a server. A browser-visible key should have narrow restrictions, such as limiting which APIs it can call and which websites can use it.

[VISUAL @ 02:59]
Slide: Visible keys, secret keys
Code (Browser):
```javascript
const key = "cxb_pk_7d21b9e0";
fetch("https://api.cxbcart.com/products", {
  headers: { "X-API-Key": key }
});
```
Code (Server):
```
SECRET_KEY=cxb_live_4f9a2c7e81d3
```

[VISUAL @ 03:08]
Slide: Restrict the browser key
Diagram:
- Key: cxb_pk_7d21b9e0
- API restrictions: Products API (ON)
- Website restrictions: cxbcart.com (ON)

[03:16] A secret key must never be placed in public client code, because anyone who can inspect that code could copy the key. API keys can be long-lived, so a leaked key may remain useful until it is revoked. They can also be exposed through source code, logs, or URLs.

[VISUAL @ 03:16]
Slide: Never ship a secret key
Code (View Source):
```javascript
const KEY = "cxb_live_4f9a2c7e81d3";
fetch("https://api.cxbcart.com/orders", {
  headers: { "X-API-Key": KEY }
});
```
(Warning: Anyone can copy this to bash)

[VISUAL @ 03:24]
Slide: Long-lived keys leak
Diagram:
- Key: cxb_live_4f9a2c7e81d3
- Expires: never
- Status: Active -> Revoked
- Leak sources: Git show, app.log, Browser history

[03:34] Prefer sending them in a request header when the provider supports it. Restrict what each key can do, and rotate or revoke keys that are no longer needed. So the best use for an API key is usually application identification, quotas, billing, and access to lower-risk services. For sensitive data or individual user permissions, it is usually only one layer, or not the right method on its own.

[VISUAL @ 03:34]
Slide: Good key hygiene
- Header: X-API-Key: ...
- Restrictions: products:read, orders:read
- Rotation: Revoked -> New Key

[VISUAL @ 03:43]
Slide: Where API keys fit best
- Best use: Application identification, Quotas, Billing, Lower-risk services
- One layer: Sensitive data, User permissions

## Basic Auth
[04:00] Now, let's move to HTTP basic authentication. Basic authentication sends a username and password with each request, encoded into a text format called Base64. That encoding is not encryption. Someone who captures the value can decode it and read the original credentials.

[VISUAL @ 04:00]
Slide: HTTP Basic authentication
Diagram:
- GET /orders/8812
- POST /orders
- username: maya
- password: s3cret
- Header: Authorization: Basic bWF5YTpzM2NyZXQ=

[VISUAL @ 04:11]
Slide: Encoding is not encryption
Diagram:
- Authorization: Basic bWF5YTpzM2NyZXQ=
- -> [Bug Icon] -> echo ... | base64 -d -> maya:s3cret

[04:20] For that reason, basic authentication should only be used over HTTPS. The password is also sent repeatedly, so a stolen credential may allow continued access until it is changed. Basic authentication has one advantage: it is straightforward and supported by many HTTP clients.

[VISUAL @ 04:20]
Slide: Basic only over HTTPS
Diagram:
- [User Icon] -> https -> [Protected API Icon]
- Authorization: Basic ...

[VISUAL @ 04:25]
Slide: Password sent repeatedly
Diagram:
- Maya:s3cret -> requests: 3 -> Valid password
- (Password sent every time)

[04:32] It can be useful for a small internal API, a controlled test environment, or a legacy service that already depends on it. Its disadvantages are significant for public or sensitive systems. Credentials are long-lived unless the server adds its own expiry or rotation mechanism. A single username and password may also provide broad access, making it harder to apply precise permissions or revoke only one client.

[VISUAL @ 04:32]
Slide: Basic has one advantage
Code:
```bash
$ curl -v -u maya:s3cret \
  https://api.cxbcart.com/orders/8812
> Authorization: Basic ...
< HTTP/1.1 200 OK
{"id": 8812, "status": "shipped"}
```
List: Useful for: Small internal API, Controlled test environment.

[VISUAL @ 04:46]
Slide: Significant disadvantages
- Public / Sensitive
- Long-lived (Rotation/Expiry needed)
- Broad access
- One client (Hard to revoke just one)

[05:06] Some APIs use basic authentication in a slightly different way. An API secret is placed in the username field, with the password left empty. That still means the secret is being sent as a basic credential. It needs the same protection as any other secret.

[VISUAL @ 05:06]
Slide: API secret as username
Diagram:
- Username: cxb_live_4f9a2c7e81d3
- Password: (empty)
- Header: Authorization: Basic Y3hiX2xpdmVfNGY5YTJjN2U4MWQzOg==

[05:23] Basic authentication is therefore simple and compatible, but it is best reserved for controlled situations where you can manage credentials carefully. It is not a good reason to reuse a human's normal account password for a program.

[VISUAL @ 05:23]
Slide: Best for controlled situations
- Strengths: Simple, Compatible
- Best for: Controlled situations
- Warning: Never reuse human passwords

## Sessions & Cookies
[05:36] For browser applications, let's talk about sessions and cookies. A session-based system usually begins when a user signs in with a username and password or another sign-in method. If the credentials are valid, the server creates a session and gives the browser a session identifier in a cookie.

[VISUAL @ 05:36]
Slide: Sessions begin at sign in
Diagram:
- Browser (cxbcart.com/login) -> Maya signs in.

[VISUAL @ 05:46]
Slide: Server creates a session
Diagram:
- Maya:s3cret -> [Protected API Icon] -> VALID
- SESSIONS Table: sid=8f3a91c2e7, user=maya
- Response: Set-Cookie: sid=8f3a91c2e7

[05:56] The browser automatically sends that cookie back to the same site on later requests. The server looks up the session identifier and uses the associated session record to determine which user is signed in and what permissions apply.

[VISUAL @ 05:56]
Slide: Cookie sent automatically
Diagram:
- Browser -> GET /orders/8812
- Header: Cookie: sid=8f3a91c2e7
- Header: Host: cxbcart.com
- -> [CXB CART SERVER] -> Session store
- sid=8f3a91c2e7 -> user: maya, role: customer

[06:09] This approach is common for traditional websites and for web applications where the browser communicates with its own backend. The server can invalidate a session centrally, which makes logout and account suspension easier to handle. The browser also manages the cookie automatically, so application code does not need to manually attach a token to every request.

[VISUAL @ 06:09]
Slide: Made for its own backend
- Traditional website (Wikipedia)
- Web application (Google Maps)

[VISUAL @ 06:16]
Slide: Invalidate centrally
Diagram:
- Session store: sid=... -> REVOKED
- Triggers: Log out, Account suspension
- Browser: fetch("/orders/8812") // no token needed in code

[06:31] However, automatic cookie handling creates a security concern called cross-site request forgery, or CSRF. A malicious website may try to cause a user's browser to send a request with its existing cookies. Applications need protections, such as appropriate SameSite cookie settings and, where needed, CSRF tokens.

[VISUAL @ 06:31]
Slide: Cookie security concern
Diagram:
- POST /orders
- Cookie: sid=8f3a91c2e7
- [CSRF Icon] Cross Site Request Forgery

[VISUAL @ 06:40]
Slide: CSRF needs protections
Diagram:
- Malicious website -> Maya's browser -> POST /orders (with cookie)
- Protections: SameSite, CSRF Token

[06:52] Session cookies should also be configured carefully. Secure cookies are sent only over HTTPS. HttpOnly cookies cannot be read by ordinary JavaScript running in the page, which can reduce the risk of token theft through some types of script injection. Cookie scope, expiration, and session invalidation all matter.

[VISUAL @ 06:52]
Slide: Configure cookies carefully
Code:
```
Set-Cookie: sid=8f3a91c2e7;
Secure;
HttpOnly;
Domain=cxbcart.com;
Path=/;
Expiration;
Session invalidation;
```

[07:14] Cookies are not themselves an authentication protocol. They are a way to carry a credential, often a session identifier. This approach is especially useful for browser-based applications whose backend manages the user's session. It is less convenient for third-party clients, such as command-line tools or independent mobile apps.

[VISUAL @ 07:14]
Slide: Cookies carry a credential
- Not an authentication protocol.
- sid=8f3a91c2e7

[VISUAL @ 07:21]
Slide: Useful for browser apps
- Especially useful: Browser-based applications (sid -> Session)
- Less convenient: Third-party clients (curl, mobile app)

## Bearer Tokens
[07:34] Next, let's understand bearer tokens. A bearer token is a credential that grants access to whoever possesses it. The word bearer is literal. If a party has the token, the server may accept it without asking for another proof that the party is the original recipient.

[VISUAL @ 07:34]
Slide: What is a bearer token
- eyJhbGciOiJSUzI1NiIsInR5cCI6...

[VISUAL @ 07:40]
Slide: The word bearer is literal
- bearer: the one who holds it
- Diagram: User with token -> GET /orders/8812 -> Token VALID -> 200 OK

[07:51] Bearer tokens are commonly sent in an authorization header. They are used by many APIs because the same basic pattern works with different token formats and issuing systems. The advantage is flexibility. A token can represent a user, an application, or a particular set of permissions. It can have an expiration time and limited scope.

[VISUAL @ 07:51]
Slide: The authorization header
Code:
```http
GET /orders/8812 HTTP/1.1
Host: api.cxbcart.com
Authorization: Bearer eyJhbGciOiJSUzI1Ni...
```

[VISUAL @ 08:01]
Slide: Tokens offer flexibility
- BEARER TOKEN
- user: maya
- app: cxb-web
- scope: orders:read
- exp: 1767225600
- -> [Protected API Icon] -> 200 OK

[08:13] The API server can validate it without asking the user to send a password with every request. The disadvantage is that a stolen bearer token can usually be replayed by whoever stole it until it expires or is revoked. Keep tokens out of logs, URLs, screenshots, and in public repositories. Use short lifetimes where practical, and protect them at rest as carefully as passwords.

[VISUAL @ 08:13]
Slide: A stolen token is replayed
Code:
```bash
$ curl ... -H "Authorization: Bearer eyJ..."
> 200 OK
$ !! # replay
> 200 OK
```

[VISUAL @ 08:26]
Slide: Keep tokens out
- Logs
- URLs
- Screenshots
- Public repositories
- Short lifetimes
- Protect at rest

[08:38] A bearer token is a way to present a credential. It does not tell us how the token was issued or what format it uses. That brings us to two common kinds of access tokens: opaque tokens and JSON Web Tokens.

[VISUAL @ 08:38]
Slide: Presenting a credential
- Authorization: Bearer eyJhbGciOiJSUzI1Ni...
- Questions: How the token was issued? What format it uses?

## Opaque & JWT
[08:52] Now, let's separate opaque tokens from JWTs. An opaque token is a random-looking value with no useful meaning to the client. When an API receives it, the server or an authorization service looks it up to determine whether it is valid and what access it represents.

[VISUAL @ 08:52]
Slide: What is an opaque token
- tk_9xQ2LmV7PR4w
- Diagram: Client -> Token -> [Protected API Icon] -> AUTH SERVICE
- AUTH SERVICE: active: true, scope: orders:read

[09:10] The main advantage is control. Because the server checks the token centrally, it can often revoke it immediately or change the permissions associated with it. The trade-off is that validation may require a database lookup or a call to another service, adding infrastructure and latency.

[VISUAL @ 09:10]
Slide: Opaque tokens give control
- TOKEN STORE: tk_... -> ACTIVE / REVOKED
- Trade-off: Lookups add latency (Database/Service call)

[09:27] A JSON Web Token, usually called a JWT, is a structured token containing claims, pieces of information such as an issuer, a subject, an audience, permissions, and an expiration time. A JWT is often signed so that the server can detect whether it has been changed.

[VISUAL @ 09:27]
Slide: A JWT holds claims
- JSON Web Token (3 parts: Header, Payload, Signature)
- Payload: { "iss": "...", "sub": "maya", "aud": "...", "scope": "...", "exp": ... }

[VISUAL @ 09:41]
Slide: Signed to detect changes
- Payload + Signature [Lock Icon]

[09:47] JWT is a token format, not an authentication protocol by itself. It can be used as an access token, an identity token, or in other ways defined by a system. It is also not automatically encrypted. A signed JWT can often be decoded by anyone who has the token, so sensitive information should not be placed inside it unless it is properly encrypted.

[VISUAL @ 09:47]
Slide: A format, not a protocol
- Token format (Yes)
- Authentication protocol (No)

[VISUAL @ 09:57]
Slide: Readable, not encrypted
- jwt.io example showing decoded payload.
- Warning: Not automatically encrypted. No "password": "s3cret" inside.

[10:10] JWTs can be useful when multiple services need to verify a token without a central lookup on every request. They can reduce repeated database checks and carry relevant claims with the request. But revoking a JWT before it expires can be harder if services validate it locally and do not check a revocation list.

[VISUAL @ 10:10]
Slide: Verify without a lookup
Diagram:
- JWT -> API -> VALID
- JWT -> Orders-service -> VALID
- JWT -> Inventory-service -> VALID
- (No central lookup needed)

[VISUAL @ 10:23]
Slide: Revocation is harder
- Revoked -> JWT (Not expired) -> Validates locally -> 200 OK

[10:31] A JWT must be validated carefully. A server needs to verify its signature and expected issuer, audience, and expiration. It should also follow the issuer's supported algorithms and token validation rules. Merely decoding a JWT and trusting its contents is not authentication.

[VISUAL @ 10:31]
Slide: Validate carefully
- Signature (VALID)
- Issuer (VALID)
- Audience (VALID)
- Expiration (VALID)
- Supported algorithm (RS256)

[VISUAL @ 10:45]
Slide: Do not trust decoding
Code:
```javascript
const claims = jwt.decode(token);
if (claims.role === "admin") // DANGEROUS
```

[10:51] Here is the practical difference. Opaque tokens tend to provide more centralized control, while JWTs can make local validation easier. Neither is automatically more secure in every architecture. The right choice depends on how the system handles revocation, validation, scale, and token lifetime.

[VISUAL @ 10:51]
Slide: The practical difference
- Opaque tokens: Centralized control
- JWTs: Local validation
- Factors: Revocation, Validation, Scale

## OAuth 2.0
[11:10] To understand how many access tokens are issued, let's look at OAuth 2.0. OAuth 2.0 is often described as an authentication method, but its main purpose is delegated authorization. It allows a client application to obtain limited access to a protected service, often with a user's consent, without asking that user to hand over their password to the client.

[VISUAL @ 11:10]
Slide: What OAuth is for
- OAuth 2.0 -> access_token
- Not just Authentication.
- Delegated authorization.

[VISUAL @ 11:24]
Slide: Access without a password
Diagram:
- User -> Client app -> Protected service
- User: Allow? -> Yes
- Client app: access_token (orders:read)
- No password: s3cret shared with client.

[11:33] Think about connecting a third-party tool to a code hosting account. The service can ask the account owner to approve specific permissions, such as reading selected repositories. The tool receives an access token with those permissions, rather than receiving the user's account password.

[VISUAL @ 11:33]
Slide: Connect a third-party tool
Diagram:
- CI Tool -> GitHub
- Authorizing OAuth apps: Read selected repositories -> Allow
- CI Tool: access_token (repo:read)

[11:49] OAuth involves a client application, an authorization server that issues tokens, and a resource server that hosts the protected API. The access token represents the permissions granted to the client. The resource server checks the token and enforces those permissions.

[VISUAL @ 11:49]
Slide: The three OAuth roles
- Client application (cxb-web)
- Authorization server (login.cxbcart.com) -> access_token
- Resource server (api.cxbcart.com) -> GET /orders/8812

[VISUAL @ 11:58]
Slide: Tokens carry permissions
- ACCESS TOKEN
- scope: orders:read
- client_id: cxb-web
- -> Resource server

[12:06] One major OAuth flow is authorization code with PKCE. It is used when a user signs in through a browser or a native application. The user is sent to the authorization server, signs in there, and approves the requested access. The client receives a temporary authorization code and exchanges it for tokens. PKCE adds a per-request proof that helps prevent an intercepted code from being misused.

[VISUAL @ 12:06]
Slide: Authorization code with PKCE
Diagram:
- Sign in -> code_verifier
- -> GET /authorize?response_type=code&code_challenge=...
- -> Sign in (maya@example.com) -> Allow (orders:read)
- -> code=SplxLOB...
- -> POST /token (grant_type=authorization_code, code=..., code_verifier=...)
- -> access_token: eyJ...

[12:32] This is the preferred general pattern for user-delegated access in modern browser and mobile clients. The client does not need to collect the user's password. Access can be limited by scopes, and tokens can expire. The trade-off is more moving parts: redirect handling, state management, token storage, refresh, consent, and careful configuration.

[VISUAL @ 12:32]
Slide: Why it is preferred
- No password
- Limited by scope
- Bearer token

[VISUAL @ 12:46]
Slide: More moving parts
- Redirect handling (/callback?code=...)
- State management (state=...)
- Token storage (access_token: ...)
- Refresh (grant_type=refresh_token)
- Consent (scope=orders:read)

[12:56] For a machine that is accessing its own resources without a human user, OAuth has the client credentials flow. A backend service authenticates itself to the authorization server and receives a token for the permissions assigned to that service. This is useful for server-to-server communication, such as one internal service calling another.

[VISUAL @ 12:56]
Slide: Client credentials flow
Diagram:
- orders-service -> POST /token (grant_type=client_credentials, client_id=orders-service)
- -> Authorization server -> access_token (scope: inventory:read)
- -> inventory-service -> Authorization: Bearer eyJ...

[13:15] It can provide short-lived credentials and precise scopes, but the client secret or private key must be protected. It also requires an authorization server and a token lifecycle to manage.

[VISUAL @ 13:15]
Slide: Protect the client secret
- Short-lived credentials
- Precise scopes
- client_secret / private_key.pem (Must be protected)

[13:28] For devices with limited input or no convenient browser, OAuth provides the device authorization flow. A command-line tool, smart television, or constrained device can display a short code. The user completes the sign-in on another device with a browser, and the original device receives authorization after approval. The trade-off is that device flows need careful anti-phishing design and should only be enabled for clients that actually need them.

[VISUAL @ 13:28]
Slide: Sign in with a short code
- Device authorization flow
- CLI tool, Smart TV, IoT device
- Display: WDJB-MJHT
- Another device: cxbcart.com/device -> Enter code -> Approve

[VISUAL @ 13:48]
Slide: Careful anti-phishing
- device-flow.yaml: phishing_warning: true, confirm_device: true

[13:55] OAuth's flexibility is also its main cost. It is a protocol with several roles, flows, tokens, scopes, and security considerations. It is usually better to use a well-maintained identity provider or library than to implement the protocol from scratch.

[VISUAL @ 13:55]
Slide: OAuth's main cost
- Roles, Flows, Tokens, Scopes, Security considerations.
- Identity provider (Yes)

[14:11] Current OAuth security guidance favors authorization code with PKCE for public clients and discourages older flows that expose tokens or ask applications to collect a user's password. The old implicit flow and the resource owner password flow are not good starting points for a new system.

[VISUAL @ 14:11]
Slide: Current security guidance
- Authorization code with PKCE (Preferred)
- Implicit flow (Discouraged - exposes token in callback)
- Resource owner password flow (Discouraged - asks for password)

## OpenID Connect
[14:31] OAuth answers the permission question. OpenID Connect adds user identity. OpenID Connect, or OIDC, is an identity layer built on top of OAuth 2.0. OAuth helps a client obtain permission to access a resource. OIDC adds a standard way for a client to learn who authenticated the user.

[VISUAL @ 14:31]
Slide: An identity layer
- OAuth 2.0 (Permission - scope:orders:read)
- OpenID Connect (Identity - sub: "maya")

[VISUAL @ 14:44]
Slide: Learn who authenticated
- OAuth (access_token)
- OIDC (id_token)

[14:54] OIDC introduces an ID token, which contains identity claims issued by an identity provider. The client can use it to establish that a user signed in with that provider, subject to proper validation. A familiar example is a website offering "Sign in with Google." The website uses an identity provider to authenticate the person, then receives information about that sign-in through OpenID Connect.

[VISUAL @ 14:54]
Slide: Identity in the ID token
- ID token (JWT)
- Claims: iss, sub, aud, email
- Diagram: Identity provider -> Client -> Authenticated

[VISUAL @ 15:07]
Slide: Sign in with Google
- CxB Academy -> Continue with Google -> Google Identity Provider -> Signed in as Maya (id_token)

[15:19] If the site also needs to call another protected API, it should use an access token intended for that API, not assume that the ID token is itself a general-purpose API access token. OIDC is the right choice when the problem is user sign-in and identity federation. It can give users a familiar sign-in experience and let applications rely on a dedicated identity provider.

[VISUAL @ 15:19]
Slide: ID token versus access token
- cxbcart.com -> Protected API
- Access token (aud: api.cxbcart.com) -> 200 OK
- ID token (aud: cxb-web) -> (Not for API)

[VISUAL @ 15:31]
Slide: When OIDC is the right choice
- User sign-in
- Identity federation
- Identity provider

[15:44] Its disadvantages are the complexity of configuring redirects, claims, sessions, token validation, and account linking. The identity provider also becomes an important dependency. One useful distinction: a passkey is a way a user can authenticate to an identity provider. OIDC can then communicate the result of that sign-in to an application. The passkey itself is not usually what the application sends on every API request.

[VISUAL @ 15:44]
Slide: The costs of OIDC
- Redirects, Claims, Sessions, Token validation, Account linking.

[VISUAL @ 15:57]
Slide: Where a passkey fits
- Passkey -> Identity provider -> OIDC -> CxB Cart

## Signed Requests
[16:13] For some service-to-service APIs, let's look at signed requests. Instead of sending a reusable secret or bearer token alone, a client can create a cryptographic signature over parts of the request. The server verifies that signature using the corresponding secret or public key.

[VISUAL @ 16:13]
Slide: Signed requests
Diagram:
- Client -> POST /orders
- Header: Host: api.cxbcart.com
- Body: {"product_id": 2041}
- Signature: HMAC-SHA256 -> 5d2a9f0c7b41e8d3...
- -> Server

[16:31] A signature can prove that the request was created by someone who holds the signing key. Depending on what is included in the signature, it can also help detect changes to the request's method, path, headers, or body. AWS Signature Version 4 is a well-known example. AWS SDKs can sign requests using the caller's AWS credentials, and the receiving service validates the signature.

[VISUAL @ 16:31]
Slide: What a signature proves
- Signing key
- Detect changes: Method, Path, Headers, Body.
- 401 Unauthorized if changed.

[VISUAL @ 16:44]
Slide: AWS Signature Version 4
- AWS SDK -> Signed request
- Authorization: AWS4-HMAC-SHA256 ... Signature=...

[16:56] This is useful in cloud environments where requests need to be linked to a specific identity and permissions are managed through cloud IAM. Signed requests can provide strong integrity and client verification. But they are more complicated than sending a simple token. The client and server must agree on exactly how the request is canonicalized and signed. Small differences in encoding, headers, or timestamps can cause verification to fail.

[VISUAL @ 16:56]
Slide: Identity through cloud IAM
- Cloud environments -> role/orders-service -> CLOUD IAM (orders:read)

[VISUAL @ 17:04]
Slide: Strong but more complicated
- Strong integrity
- Client verification
- Canonicalization agreement (Client vs Server)
- 401 Unauthorized on mismatch.

[17:25] Signatures also do not encrypt the request. HTTPS is still required. And to prevent an attacker from capturing a valid signed request and replaying it, systems often include timestamps, short validity windows, and unique nonces. Request signing is a good fit when the API needs cryptographic proof tied to a request, especially for cloud APIs, financial integrations, or systems that need replay protection. It is usually unnecessary for a simple internal API that can be securely protected with short-lived tokens.

[VISUAL @ 17:25]
Slide: Stop replayed requests
- HTTPS
- Timestamp
- Validity window
- Unique nonce

[VISUAL @ 17:39]
Slide: When signing fits
- Good fit: Cloud APIs, Financial integrations, Replay protection.
- Usually unnecessary: Simple internal API.

## Mutual TLS
[17:57] A related approach is mutual TLS. In ordinary TLS, the client verifies the server's certificate. In mutual TLS, often shortened to mTLS, the server also asks the client to present a certificate. Both sides can then verify each other during the secure connection.

[VISUAL @ 17:57]
Slide: Ordinary vs mutual TLS
- Ordinary TLS: Client verifies Server.
- Mutual TLS (mTLS): Server also verifies Client.

[18:16] This is common in service-to-service environments, partner integrations, and systems where an organization controls the client devices or servers. A certificate can identify a particular service or organization, while network and application policies determine what that identity may do.

[VISUAL @ 18:16]
Slide: Where mTLS is common
- Service-to-service
- Partner integrations
- Controlled devices
- Certificate (CN=orders-service) -> Network/Application policy

[18:34] mTLS has a strong advantage. The client needs to prove possession of a private key associated with its certificate, not merely present a copied password. It can also authenticate the client at the connection level, before the API handles the request.

[VISUAL @ 18:34]
Slide: Prove the private key
- Client -> Private key -> CertificateVerify -> Server
- Connection level authentication.

[18:49] The operational challenge is certificate management. Certificates must be issued, deployed, renewed, and revoked. A missed renewal can break production traffic, while a poorly protected private key can undermine the whole setup. mTLS is also less convenient for a browser application used by the general public.

[VISUAL @ 18:49]
Slide: Certificate management
- Issued, Deployed, Renewed, Revoked.
- Missed renewal (Warning)
- Private key protection.
- Less convenient for public browser apps.

[19:09] mTLS is especially useful for controlled service-to-service and business-to-business connections. It can also be combined with OAuth, so the certificate identifies the client while an access token describes what the client is allowed to access.

[VISUAL @ 19:09]
Slide: Combine mTLS with OAuth
- Service-to-service / B2B
- mTLS (Identifies the client)
- OAuth (Allowed to access)

## DPoP Tokens
[19:25] For higher-risk systems, let's discuss proof-of-possession tokens. Most bearer tokens work for anyone who possesses them. Proof-of-possession methods add another requirement: the client must prove it holds a cryptographic key associated with the token.

[VISUAL @ 19:25]
Slide: Proof of possession
- Bearer tokens (Anyone who holds it)
- Proof of possession (Must prove it holds a key)

[19:40] One example is DPoP, which stands for demonstrating proof of possession. The client creates a signed proof for a particular request. The authorization server can bind the access token to the client's public key, and the API can require a matching proof when the token is used.

[VISUAL @ 19:40]
Slide: Bind tokens with DPoP
- DPoP: Demonstrating Proof of Possession
- Client -> DPoP PROOF (POST, url) -> Authorization server
- ACCESS TOKEN (sub: maya, cnf: jkt: ...)
- API -> requires matching proof.

[19:57] This can reduce the usefulness of a stolen token because the token alone is not enough. The attacker would also need access to the corresponding private key. The cost is added complexity. The client has to create proofs, the server has to validate them, and both sides need to handle replay protection correctly.

[VISUAL @ 19:57]
Slide: A stolen token alone
- Token alone -> 401 Unauthorized (invalid_dpop_proof)

[VISUAL @ 20:06]
Slide: Added complexity
- Client: signJWT(privateKey, ...)
- Server: verifyJwt(proof, token.cnf.jkt)

[20:17] DPoP is not a replacement for OAuth or an access token. It is an added protection for tokens in systems that support it. This approach can be useful for public clients or high-risk environments where token theft is a serious concern.

[VISUAL @ 20:17]
Slide: An added protection
- DPoP + Access token + OAuth
- Public clients
- High-risk environments

## SAML
[20:32] For an ordinary internal service, short-lived scoped tokens, protected secret storage, and strong monitoring may be a more practical starting point. What about credentials that exist mainly inside an enterprise? Many companies use SAML for single sign-on.

[VISUAL @ 20:32]
Slide: Practical starting point
- Internal service
- Short-lived scoped tokens
- Protected secret storage
- Strong monitoring

[20:46] SAML is an identity and federation standard commonly used to let employees sign in through a corporate identity provider. SAML is often part of the browser sign-in process, rather than the credential a client sends to every API. An API platform may accept an OIDC or OAuth token after the user signs in through the organization's identity system.

[VISUAL @ 20:46]
Slide: SAML for single sign-on
- SAML Assertion
- Corporate identity provider

[VISUAL @ 20:56]
Slide: SAML at sign-in
- Sign In -> POST /saml/acs -> Authorization: Bearer eyJ...

[21:11] The advantage is that SAML is widely established in enterprise identity environments. The disadvantage is that it involves complex assertions, configuration, and integrations, and it may not be the simplest direct way for a modern API client to authenticate each request.

[VISUAL @ 21:11]
Slide: Established but complex
- Advantage: Widely established.
- Disadvantage: Complex assertions, Configuration, Integrations.

[21:29] So, if you hear that a company uses SAML authentication, ask where SAML is used. It may authenticate users to the enterprise identity provider, while OAuth access tokens protect calls to the company's APIs.

[VISUAL @ 21:29]
Slide: Ask where SAML is used
- Users -> SAML -> Identity provider -> OAuth -> APIs

## Webhooks
[21:44] APIs also receive requests from other systems. So, let's cover webhooks. A normal API client sends a request to a server. A webhook reverses the direction. An external service sends an event to your application when something happens.

[VISUAL @ 21:44]
Slide: Webhooks reverse direction
- API client -> GET /orders/8812 -> Server
- External service -> POST /webhooks -> Your application

[22:00] For example, a payment service may send your application an event saying that a payment succeeded. Your application needs to know that the event really came from the payment provider and was not modified in transit. A common pattern is a signed webhook. The provider uses a secret to create a signature over the event body, and your server verifies that signature before processing the event.

[VISUAL @ 22:00]
Slide: Is the event genuine?
- Payment service -> CxB Cart
- Really from sender?

[VISUAL @ 22:11]
Slide: A signed webhook
- Provider -> Secret -> webhook-signature -> Your server
- Signature VALID -> Process event.

[22:23] Providers may also include a timestamp so your system can reject old events that are being replayed. The advantage is that your application can receive events without repeatedly polling the provider. The disadvantage is that webhook endpoints are exposed to the network and need robust signature verification, replay protection, and idempotency.

[VISUAL @ 22:23]
Slide: Webhook trade-offs
- Advantage: Receive events (No polling).
- Disadvantage: Exposed to network, Signature verification, Replay protection, Idempotency.

[22:44] Idempotency means that if the same event is delivered more than once, processing it again does not accidentally repeat the operation. A webhook signature authenticates the event sender and protects the signed content. It does not prove that the event should cause every possible action. Your application still needs to check the event type, account, amount, and business rules.

[VISUAL @ 22:44]
Slide: What idempotency means
- evt_1042 -> PROCESSED -> Order 8812
- evt_1042 (again) -> PROCESSED (already done)

[VISUAL @ 22:51]
Slide: Check the business rules
- Event + Signature -> Sender? Content?
- Your application: Event type, Account, Amount, Business rules.

## Other Methods
[23:06] There are a few methods you'll encounter mostly in older or specialized systems. HTTP digest authentication uses a challenge-response process so that the password itself is not sent in the same way as basic authentication. It has limited use in modern public APIs and is mostly relevant when maintaining legacy systems.

[VISUAL @ 23:06]
Slide: Digest challenge response
- HTTP Digest authentication
- username: maya, password: s3cret, nonce: ...
- Authorization: Digest response="..."
- Limited use.

[23:26] Some enterprise environments use Kerberos or integrated Windows authentication within a managed network. These methods can work well when identity, devices, and infrastructure are controlled by the organization, but they are less common for public APIs consumed by arbitrary external clients.

[VISUAL @ 23:26]
Slide: Inside a managed network
- Kerberos, Windows
- Identity, Devices, Infrastructure.
- Less common for public APIs.

[23:44] There are also signed URLs, such as temporary download or upload links. These are not a general identity system, but they allow someone who holds the URL to access a specific resource for a limited time. A cloud storage service might issue a link that permits uploading one file for a short period.

[VISUAL @ 23:44]
Slide: Temporary signed URLs
- https://storage.example.com/photo.jpg?expires=...&signature=...
- Specific resource, Limited time, Signature.

[24:03] A signed URL is convenient because the recipient does not need a full account or a long-lived API credential. But anyone who obtains the link may be able to use it until it expires, so keep its permissions narrow and its lifetime short. Treat it like a temporary bearer credential.

[VISUAL @ 24:03]
Slide: A temporary credential
- Recipient: No account, no API key -> 200 OK
- Anyone: No account, no API key -> 200 OK (until expires) -> 403 Forbidden (after)

## Choosing
[24:20] How do you choose the right method? Let's turn everything we've covered into a practical decision. If the API is public and only needs to identify a project for quotas or billing, a restricted API key may be enough. If it contains sensitive data or needs to distinguish individual users, do not rely on a shared API key alone.

[VISUAL @ 24:20]
Slide: Choose the right method
- Public API -> project: cxb-cart (Quotas/Billing) -> Restricted API key may be enough.
- Sensitive data / Individual users -> Do not rely on key alone.

[24:41] If a browser-based website needs to remember a signed-in user and call its own backend, a secure session cookie is often a strong, straightforward choice. Add appropriate cookie settings and CSRF protections.

[VISUAL @ 24:41]
Slide: Websites use session cookies
- Maya signed in -> Secure session cookie
- Set-Cookie: sid=...; Secure; HttpOnly; SameSite=Lax
- X-CSRF

[24:55] If a user is granting a third-party application access to their account, use OAuth authorization code with PKCE. If the application also needs standardized information about who signed in, use OpenID Connect.

[VISUAL @ 24:55]
Slide: Third-party apps use OAuth
- Third-party app -> Allow -> OAuth (Authorization code with PKCE)
- OpenID Connect (sub: "maya")

[25:09] If one backend service needs to call another, consider short-lived OAuth client credentials tokens, workload identity, or mTLS depending on the environment and risk. For a tightly controlled cloud integration, request signing, such as AWS Signature Version 4, may be the natural choice.

[VISUAL @ 25:09]
Slide: Services calling services
- orders-service -> inventory-service
- Short-lived Client credentials, Workload identity, mTLS.
- Cloud integration -> Request signing (Signature Version 4).

[25:29] If a system needs stronger protection against stolen tokens, consider sender-constrained methods, such as DPoP or certificate-bound tokens, but only if both the clients and servers can support them correctly. For temporary access to one file, a narrowly scoped signed URL may be more practical than issuing a full account credential. For incoming webhooks, verify the provider's signature and protect against replay.

[VISUAL @ 25:29]
Slide: Bound tokens, signed URLs
- Stolen token protection -> Sender-constrained (DPoP, Certificate-bound tokens).
- Temporary access to one file -> Narrowly scoped signed URL.

[VISUAL @ 25:50]
Slide: Verify every webhook
- POST /webhooks
- Webhook-Signature, Webhook-Timestamp.

[25:56] These methods are not mutually exclusive. A request can travel over HTTPS, use an mTLS client certificate to identify a service, carry an OAuth token to express permissions, and pass through a gateway that enforces rate limits. Each layer answers a different question.

[VISUAL @ 25:56]
Slide: One request, many layers
- GET /orders/8812
- HTTPS
- mTLS (CN=orders-service)
- OAuth token (scope: orders:read)
- Gateway (429 Too Many Requests)

## Security Habits
[26:14] Before we finish, let's cover the security habits that apply everywhere. Never hardcode secret credentials into public source code. Keep server-side secrets in an appropriate secret manager. Restrict access to the people and services that need them, and rotate credentials when they may have been exposed.

[VISUAL @ 26:14]
Slide: Habits that apply everywhere
- Never hardcode (apiKey = "cxb_live...")
- Secret manager
- Restrict access (Leo, orders-service)
- Rotate

[26:34] Give each credential only the permissions it needs. Prefer short-lived credentials where practical. Build a process to revoke access when a user, device, or service should no longer have it.

[VISUAL @ 26:34]
Slide: Give only what it needs
- tk_... -> orders:read (Yes), orders:write (No)
- Short-lived
- Revoke access (User, Device, Service)

[26:45] Avoid sending credentials in URLs. URLs can appear in logs, browser history, analytics systems, and monitoring tools. Prefer the authorization or provider-recommended headers. Log authentication and authorization events, but do not log raw passwords, API secrets, or access tokens. Monitor for unusual usage and apply rate limits to reduce abuse.

[VISUAL @ 26:45]
Slide: No credentials in URLs
- api_key=cxb_live... (Warning)
- Logs, Browser history, Analytics, Monitoring tools.

[VISUAL @ 26:55]
Slide: Log events, not secrets
- tail -f auth.log
- event=login user=maya result=success
- password=*****
- Monitoring: Rate limit.

[27:10] Finally, understand your error responses. A 401 unauthorized response generally means the request lacks valid authentication. A 403 forbidden response generally means the server understood who is making the request but will not allow that action. Exact API behavior can vary, but the distinction helps diagnose whether the problem is identity or permission.

[VISUAL @ 27:10]
Slide: Know your error responses
- GET /orders/8812 -> 401 Unauthorized (WWW-Authenticate: Bearer)
- DELETE /orders/8812 -> 403 Forbidden (error: insufficient_scope)
- Identity or permission.

## Recap
[27:34] Let's bring the whole ecosystem together. API authentication is not one technology. It is a set of patterns for identifying users, applications, devices, and services, and for proving that each request should be trusted.

[VISUAL @ 27:34]
Slide: The whole ecosystem
- Users, Applications, Devices, Services -> [Protected API Icon]

[27:48] API keys are simple and useful for identifying applications, but usually do not identify individual users. Basic authentication is easy to understand, but carries reusable credentials and must be protected with HTTPS. Cookies and sessions are common for browser applications. Bearer tokens are a flexible way to present access, while opaque tokens and JWTs are different ways to represent those credentials.

[VISUAL @ 27:48]
Slide: Keys and Basic authentication
- API KEYS (Applications)
- BASIC AUTHENTICATION (maya:s3cret)

[VISUAL @ 28:03]
Slide: Sessions and bearer tokens
- Cookie: sid=...
- Bearer eyJ...
- Opaque tk_...
- JWT eyJ...

[28:15] OAuth delegates access. OpenID Connect adds user identity. Request signing and mTLS provide stronger proof of the client or request. DPoP can bind tokens to a key. Signed webhooks verify incoming events, and signed URLs grant narrow, temporary access to a resource.

[VISUAL @ 28:15]
Slide: Delegation and stronger proof
- OAuth (scope: orders:read)
- OpenID Connect (sub: "maya")
- Request signing and mTLS (Signature)
- DPoP

[VISUAL @ 28:30]
Slide: Signed webhooks and URLs
- POST /webhooks (X-Signature)
- Signed URL (expires=...)

[28:35] The right question is not which method is the most secure in isolation. It is: who is calling, what are they trying to access, where does the client run, how sensitive is the data, and how will we issue, limit, monitor, rotate, and revoke that credential? Once you answer those questions, choosing an API authentication method becomes much easier and much safer.

[VISUAL @ 28:35]
Slide: The right question
- Which method is the most secure? (No)
- Answer those questions:
  - Who is calling?
  - What are they trying to access?
  - Where does the client run?
  - How sensitive is the data?
  - Lifecycle: Issue, Limit, Monitor, Rotate, Revoke.
- Much easier, much safer.
