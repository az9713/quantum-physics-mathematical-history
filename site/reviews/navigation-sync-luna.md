# Independent navigation-sync code review

## Verdict

**Bounded code review PASS** for the coordinated sync/recovery workflow at these exact hashes:

- planner: `chapter-navigation-sync-plan.py`, SHA-256 `1ba286b5d7ea5f9dfcf7ec5c00e8d8a803d66a795fa7b128f2ee49e34d4e430a`
- apply: `chapter-navigation-sync-apply.py`, SHA-256 `82ecf884e202342465dad25b933421c335526cf5ca15bf0bad6f60a0955bd0af`
- recovery: `chapter-navigation-sync-recover.py`, SHA-256 `ed395585d9b7d1dfffec5a27ebe4272562f4c282e5b3a3053fac23ce9da957aa`
- shared validator: `chapter_navigation.py`, SHA-256 `eea0877960964033c2f3db689c8c9be3bc65af7b4f888100b84cc487e9f3590b`

I independently checked the proposal audit/manifest/index/CSS and author-block hash gates; the canonical-file set and per-file raw/science/candidate hashes; the journal path, duplicate-entry and content-hash checks; atomic snapshot installation; precommit rollback; committed-sync finalization; and atomic failure-record replacement. The required coordinated writer hold is part of the workflow and must cover chapters, index, CSS, proposal, external-block record, manifest, audit, journal, failure record, and the canonical file set.

## C70-S02 three-page candidate and current apply gate

Using the live 93-page canonical set, current manifest templates, and exact live navigation blocks, I independently regenerated the candidate bytes in memory. Exactly three pages change:

| Page | Current raw SHA-256 | Science SHA-256 after removing owned navigation | In-memory candidate SHA-256 |
|---|---|---|---|
| `ch70.html` | `e8d42e7be1d720a1727e8a41368584198913d16046473c050591cab0115f1434` | `ea2331532671ebe289b4def115ef0d6163840d44def1609d57a6cf994d2d0cdd` | `451d316dc40b72c6cc8eb1ca89a7d517b60a6c98420b752e26cc97774fdd79fd` |
| `ch70-s01.html` | `d457ad7bc753f717bfe34f5283bc858225e0ad002f32d4c46bb892cddc614a17` | `c92eab4599e8577b71adab163f8c056b54612a772014380b9300886e9fa9bd52` | `5e3cecc979be5c039132914ed8ddc37545311445d009f0b9bd00ee32f4eb3689` |
| `ch70-s02.html` | `4024837ad6ea1c747418e859f84c2d423c765fbf05b96da98373eb6b249de424` | `8f7d5752fc89c55d74b66995e62a751b7451da110305d9f91e4f3df50b5cf785` | `47511303bd5acccace0feae2929671c24e257aeba8c4298ea013b8988f9179eb` |

The generated links are coherent: C70 links to both supplements; C70-S01 leads to S02; S02 returns to S01 and its parent, then advances to C71. The C70-S02 index link is currently absent (index SHA-256 `d3bf59ba0a9d0964f82a87161ef80fbdd7267f70da9269f15fc2e1a6dfac3f38`). The live external-block record SHA-256 is `272f44daaf377abf37405b5ef3c7f72620e7c7f7cc513ee5310b5f6fdf434722` and still binds old S02 raw/science hashes `580c0c84…` / `b463cdc8…`; the saved proposal SHA-256 is `7a7601b137a6e02ae780a3d140abb65fd5f00fb34cf9f09eedcffed0f28c7ef5` and binds stale raw `a4250e73…`. The current proposal is therefore not executable, and the planner must not be treated as having produced the above candidate. First add the index link, refresh the external-block record from the held S02 bytes, then generate and review a fresh proposal. **No sync was run and no chapter HTML was changed during this review.**

## Verification performed

The planner binds the proposal to the applied manifest, audit, external-block record, index and CSS. Apply rejects stale proposal bytes, missing new-file index links, unrecognized author markers, duplicate/changed navigation templates, and any raw/science/candidate hash mismatch before it writes a chapter. It snapshots old evidence and raw/science bytes, journals every changed chapter, rechecks inputs, then replaces only exact candidate bytes. The committed-state marker is the transaction commit point. Precommit failures restore only bytes still equal to the recorded candidates; unknown concurrent edits are left untouched and recorded for reconciliation.

Recovery validates every journal entry against the canonical file set, rejects duplicate or path-escaping entries and malformed hashes, and checks every current file against the journal’s before/after hashes before writing. An `IN PROGRESS` journal rolls back known candidate bytes; a `COMMITTED` journal is finalized only when all chapter and metadata successor hashes still match. Failure records are archived by content hash and replaced atomically before the journal is removed. A new apply is refused while an unresolved `PARTIAL` record remains.

I ran the isolated synthetic transaction test at SHA-256 `0614733a09d558ec0a3ef3bbf95b22b0ac0f19d8e1709917456cf1f9271e1b33`. It passes both failure immediately after the first chapter replacement followed by exact rollback, and failure after the durable COMMITTED marker followed by committed-state recovery. It confirms that only the synthetic parent/new supplement change and that old bytes are archived. The EOL self-test at SHA-256 `8ebe8ea89972903d012685fbb6390492074c591959053571fef3a1b238c29f26` passes LF, CRLF, mixed-block, round-trip, altered-block, duplicate-block and missing-block cases. All five reviewed Python files compile.

## Limits

This is a static/code and isolated synthetic review, not an execution of the C70 sync on project chapters. The live author-block record, proposal and index are stale as described above, so a current proposal still needs a fresh review after those inputs are aligned. The scripts rely on a coordinated hold; they do not acquire an interprocess lock themselves.

## Superseding durability/recovery audit (2026-12-10)

**Revised verdict: NOT READY for live application.** This addendum supersedes the bounded code PASS above for the exact held code set: planner `1ba286b5d7ea5f9dfcf7ec5c00e8d8a803d66a795fa7b128f2ee49e34d4e430a`, apply `82ecf884e202342465dad25b933421c335526cf5ca15bf0bad6f60a0955bd0af`, recovery `ed395585d9b7d1dfffec5a27ebe4272562f4c282e5b3a3053fac23ce9da957aa`, shared validator `eea0877960964033c2f3db689c8c9be3bc65af7b4f888100b84cc487e9f3590b`, synthetic harness `0614733a09d558ec0a3ef3bbf95b22b0ac0f19d8e1709917456cf1f9271e1b33`.

1. **The transaction is exception-recoverable but not crash-durable as described.** Snapshot payloads flush and `fsync` their file before installation, but the journal (both IN PROGRESS and COMMITTED), chapter/metadata replacement temporaries, recovery writes, and failure-record temporaries are not flushed and `fsync`ed before `os.replace`. Directory entries are not synced. A power loss can therefore lose a journal/marker or a replacement in an order that the Python exception-injection test does not model. Add durable write/replace helpers (flush+fsync file, and sync directory metadata where the platform supports it) at transaction boundaries, or narrow the promise explicitly to handled process exceptions and require manual reconciliation after abrupt process/system failure.
2. **Recovery omits external-state bindings.** Although the journal stores `proposal_sha256`, recovery never verifies it or the current proposal, index, CSS, external author-block record, or canonical file set before restoring chapter/manifest/audit bytes. It also has no journal-bound expected pre-sync failure-record hash, so it can replace an altered diagnostic record as if it were the transaction's own record. A later index/CSS/canonical-set or failure-record change after interruption could make recovery restore navigation against stale inputs or overwrite unknown diagnostics. Bind those exact expected hashes/states in the journal and reject all mismatches before any writes; include a full read-only preflight and retain the coordinated hold.
3. **Commit verification should read back metadata.** The apply path verifies all chapter candidates before marking COMMITTED but does not explicitly read back and hash the installed manifest and audit after both replacements. Verify those exact successor hashes before installing the COMMITTED marker.

The pure planner/apply gates do correctly fail closed on the current stale C70-S02 author-block record: live S02 is raw `4024837ad6ea1c747418e859f84c2d423c765fbf05b96da98373eb6b249de424`, while the external record pins raw `580c0c84…`; the current block templates also differ. Its saved proposal is stale and must not be applied. No project sync or recovery was run in this audit. The synthetic harness is an isolated process-exception test, not evidence for abrupt-crash durability or recovery after external state changes.

## Held successor review (2026-12-10)

**Bounded static code review: PASS for the held recovery/apply logic under its stated coordinated writer hold and ordinary process-exception model.** This supersedes the NOT READY verdict above for the exact successor set:

- planner `chapter-navigation-sync-plan.py`: `1ba286b5d7ea5f9dfcf7ec5c00e8d8a803d66a795fa7b128f2ee49e34d4e430a`
- apply `chapter-navigation-sync-apply.py`: `6e26199e2558d507a1ccd9ccf626a90cbc566a3badfe3e5fa694ffec91e31ece`
- recovery `chapter-navigation-sync-recover.py`: `3105867f70dcf1f3abe9bb9f3ca79be95c3dbb9ac623716eb4d2d3dcccdc6044`
- shared validator `chapter_navigation.py`: `eea0877960964033c2f3db689c8c9be3bc65af7b4f888100b84cc487e9f3590b`
- isolated synthetic harness `chapter-navigation-sync-synthetic-test.py`: `269a9f4651905a098ddad04e25d5ea87e2ab91eb13305e5ecf6ce88ea5eb2874`

The successor closes the earlier concrete findings: recovery binds proposal/index/CSS/external-block hashes and the exact canonical page set, validates every page’s pre/post digest, checks the failure-record state, and verifies installed manifest/audit bytes before the process-level COMMITTED marker. A failed automatic rollback now binds the generated PARTIAL record hash in the journal; recovery accepts that exact record and rejects a changed one. The inspected synthetic harness adds a rollback-failure case, along with clean rollback, external-conflict refusal, and postcommit cleanup. I did not rerun that harness in this review; its reported result is author evidence, while the verdict here is from static inspection of the held code and test logic.

**Application remains blocked by stale inputs.** The live canonical set now has 95 files (72 main chapters and 23 supplements), including C24-S01 and C70-S03. The saved proposal remains at 93 rows and is not executable. The external author-block record still pins old C70-S02 bytes, while the live C70-S02 is `4024837ad6ea1c747418e859f84c2d423c765fbf05b96da98373eb6b249de424`; its marker blocks also differ. The index and author-block record must be reconciled, then a fresh proposal generated and independently checked under the coordinated hold before any apply. No live apply or recovery was run.

The code explicitly does not promise power-loss durability. Its process-level replace/rollback checks are adequate for the stated held workflow, but abrupt termination or system loss requires manual inspection of journal and snapshots. There is also a narrow fail-closed case: interruption after writing a PARTIAL failure record but before recording its hash in the journal leaves the automatic recovery gate closed for human reconciliation. These limitations are now explicit and do not permit overwriting unknown state.
