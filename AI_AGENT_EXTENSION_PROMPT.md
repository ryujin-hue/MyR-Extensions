# MyR Native Extensions Repository — AI Agent Development Prompt

Act as a senior software engineer, API designer, and application-security engineer. Work directly in:

- Repository: https://github.com/ryujin-hue/MyR-Extensions
- Target branch: `main`
- Consumer application: https://github.com/ryujin-hue/MyR

## Mission

Audit the existing repository and complete a secure, versioned, declarative extension catalogue compatible with the MyR Android app. Preserve existing schemas, sample fixtures, validator, index, and workflows unless a change is required and documented.

## Architecture and format

Extensions are declarative JSON data, not executable plugins. Do not create or accept arbitrary APK, DEX, JAR, JavaScript, scripts, native libraries, dynamic class loading, or remote code execution.

Maintain a clear repository structure, including the existing:
- `index.json`
- `schemas/`
- `extensions/<extension-id>/manifest.json`
- `extensions/<extension-id>/source.json`
- `tools/`
- `.github/workflows/`

Use the existing schema files as the source of truth and keep the app's contract in sync.

## Manifest contract

Version 1 manifest fields:
- `schemaVersion`
- `id`
- `name`
- `version`
- `apiVersion`
- `language`
- `description`
- `baseUrl`
- `capabilities`
- `permissions`
- `entry`

Use `schemaVersion: 1`, `apiVersion: 1`, `entry: "source.json"`, and only the `network` permission for v1. IDs must be stable and unique. Versions must be validated consistently.

## Supported capabilities

Define and validate the v1 declarative configuration for:
- `search`
- `details`
- `chapters`
- `pages`
- `latest`

Use HTTP GET only and endpoint paths relative to the declared `baseUrl`. Define explicit request parameter mappings and response parsing rules that the MyR app can safely interpret. Do not invent a contract that differs from the app's `docs/EXTENSION_SPEC.md`; if a mismatch exists, document it and coordinate a backward-compatible contract update.

## Security and integrity

- HTTPS only; reject insecure URLs.
- Restrict requests to explicitly declared, validated hosts.
- Require redirect validation by the consuming app.
- Define bounded timeouts and maximum response sizes.
- Validate every manifest and source file with JSON Schema.
- Calculate SHA-256 hashes for extension files and ensure the index binds each extension to its expected hash.
- Sign the repository index with Ed25519; document public-key pinning and key rotation for the consuming app.
- Reject duplicate IDs, unknown permissions, unsupported API versions, malformed URLs, invalid hashes, and invalid signatures.
- Never commit private signing keys or secrets. Use GitHub Actions secrets for signing where configured; fail safely and explain setup when unavailable.
- Only include sources that are owned, licensed, public-domain, or explicitly authorized. Do not implement DRM, paywall, login, or access-control circumvention.

## Validator and CI

Strengthen the existing Python validator and GitHub Actions to check:
1. JSON syntax and schema validity.
2. Unique and well-formed extension IDs.
3. Supported schema/API versions and capabilities.
4. Allowed permissions only.
5. HTTPS base URLs and valid relative endpoints.
6. All referenced files exist and are within the expected extension directory.
7. SHA-256 hashes match actual file contents.
8. Index signature verification when a trusted public key is configured.
9. No unindexed extension files or dangling index entries, according to the documented policy.

Add meaningful automated tests and clear error messages. Do not make CI report success when cryptographic verification was skipped; distinguish an intentional development mode from production verification.

## Sample extension policy

Keep sample fixtures clearly marked as test fixtures and never present them as a working third-party source. Only add a real extension when its source is authorized and its actual response format has been tested. Do not fabricate endpoints, content, or successful results.

## Compatibility and documentation

Document:
- Manifest and source JSON format.
- Capability request/response contract.
- Hash and signature generation/verification.
- Public-key pinning and rotation.
- How to add, validate, and release an authorized extension.
- Compatibility requirements for the MyR app.

Coordinate changes with https://github.com/ryujin-hue/MyR and its `docs/EXTENSION_SPEC.md`. Avoid breaking existing v1 consumers.

## GitHub rules

- Commit directly to `main`; do not create a pull request.
- Preserve existing history and working workflows.
- Do not commit private keys, passwords, tokens, or generated secrets.
- Keep CI enabled and fix failures introduced by your changes.

## Completion report

Report the actual repository structure, changes made, real authorized extensions (if any), validator/test results, workflow status, commit SHA, signature/key configuration status, and remaining limitations. Do not claim an extension is functional unless it has been validated and tested against a real authorized source and the MyR app contract.