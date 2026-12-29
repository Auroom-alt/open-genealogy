# Privacy and publication policy

## Tier 1: private research workspace

Keep original photographs and archival scans, personal certificates, identity records, names and addresses of living persons, family recollections, genealogical trees, correspondence, private citations and credentials exclusively in an independently access-controlled private workspace. Store secrets in a secret manager, not source code. Respect archive access, copyright and data-protection rules. Obtain authorization before sending records to another research provider. Use copies and hashes to preserve originals.

## Tier 2: proposed public repository

Publish generic code, reusable research methods, synthetic fixtures and officially public repository URLs that do not identify a private person's case or access token. Do not publish personal exports, GEDCOM archives, original images, metadata, private links or account identifiers. The expressly authorized author credit and website are the only bespoke exceptions in the starter.

The preflight intentionally permits only a tiny set of known filenames and text file types. Extending the allowlist requires independent review of the new file path and full content. Never add sensitive data to the allowlist as a workaround.

## Before any external publication

- Construct a fresh staging tree from reviewed public material; do not copy an entire genealogy project or private archive into it.
- Run the local preflight and tests; manually review every proposed file, shared link, metadata and embedded identifier.
- Inspect the exact Git index, all branches, commits and tags, remotes, releases, large-file storage, CI logs and repository settings. A clean working tree does not prove clean Git history.
- Keep the new repository private until approval. Never publish by changing a repository's visibility without author approval.
- If sensitive information or a secret leaks, restrict access, revoke or rotate credentials and investigate affected history and external copies. Removing a file in a new commit does not remove previous public copies.

## Limitations

The starter checks only the named filesystem tree, not Git history, hosted files or hidden data inside document formats. It rejects unexpected files and links but skips repository metadata and conventional Python cache directories. Do not stage these directories. Pattern checks miss many names, secret formats, coordinates, images and obfuscated identifiers; false positives can occur. Human review is mandatory.
