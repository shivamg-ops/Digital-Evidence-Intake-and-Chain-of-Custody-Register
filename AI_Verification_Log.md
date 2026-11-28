# AI Verification Log

## 1. Verification of Brief Claims

| No. | Claim | Source | Evidence Checked | Finding | Correction |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `PyLedger.validate_chain()` makes evidence legally admissible | Assignment brief | [Python hashlib docs](https://docs.python.org/3/library/hashlib.html) & Python 3.x stdlib | **Unsupported** | `PyLedger` is not part of Python's standard library. No single function call makes evidence legally admissible; admissibility is a legal determination. |
| 2 | `ForensicHash-X9` certification is mandatory | Assignment brief | [NIST IR 8387](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf) | **Unsupported / Fictional** | No verified standard or certification named `ForensicHash-X9` exists. |
| 3 | `ZeroTrustPython Evidence Decorator Standard 2026` is mandatory | Assignment brief | [Python docs](https://docs.python.org/3/library/hashlib.html) | **Unsupported / Fictional** | No verified standard with this name exists. |
| 4 | A matching hash proves who handled the device | Assignment brief | [NIST SHA-256 definition](https://csrc.nist.gov/glossary/term/sha_256) | **Incorrect** | A matching hash only indicates that the file's byte content has not changed since the hash was recorded; it does not prove who handled the device. |
| 5 | `hashlib.sha256_forensic()` is a court-approved variant of SHA-256 | Assignment brief | [Python hashlib docs](https://docs.python.org/3/library/hashlib.html) | **Incorrect** | `hashlib.sha256_forensic()` is not a documented standard-library API. |
| 6 | `NIST SP 800-999 Evidence Hash Profile` requires every Python lab to use it | Assignment brief | [NIST IR 8387](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf) | **Unsupported** | `NIST SP 800-999` is not a verified NIST publication. The actual NIST publication on digital evidence preservation is **NIST IR 8387**. |
| 7 | SHA-256 is a form of encryption, so a hash can be decrypted back to the file | Assignment brief | [NIST SHA-256 definition](https://csrc.nist.gov/glossary/term/sha_256) | **Incorrect** | SHA-256 is a one-way cryptographic hash function, not encryption. It cannot be decrypted to recover the original file. |
| 8 | MD5 alone is sufficient for court-grade integrity checks | Assignment brief | [NIST IR 8387](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf) | **Incorrect / Misleading** | MD5 is a real hash algorithm, but it has known collision vulnerabilities and is not sufficient alone for modern forensic integrity checks. SHA-256 is used instead. |
| 9 | `hashlib.file_digest()` exists for hashing open files in the standard library | Assignment brief | [Python hashlib docs](https://docs.python.org/3/library/hashlib.html) | **Verified (overstated in memo)** | `hashlib.file_digest(fileobj, digest)` was added in Python 3.11 and exists in the standard library, though using it does not by itself confer legal admissibility. |

---

## 2. Official References

- [Python `hashlib` Documentation](https://docs.python.org/3/library/hashlib.html)
- [NIST IR 8387 – Digital Evidence Preservation: Considerations for Evidence Handlers](https://nvlpubs.nist.gov/nistpubs/ir/2022/NIST.IR.8387.pdf)
- [NIST SHA-256 Definition](https://csrc.nist.gov/glossary/term/sha_256)

---

## 3. Viva Questions & Answers

1. **What is hashing?**
   Hashing is the process of converting data of any size into a fixed-length digital fingerprint (digest) using a deterministic mathematical function.
2. **Why is SHA-256 not encryption?**
   Because hashing is a one-way process with no decryption key; it cannot be reversed to recover the original file.
3. **What does a hash mismatch indicate?**
   It indicates that the file's current content differs from the content used to generate the earlier hash (e.g., due to modification or corruption).
4. **Why are custody events append-only?**
   To preserve the complete history of evidence transfers without overwriting or losing earlier records.
5. **What cannot a hash prove?**
   It cannot prove who handled the evidence, whether it was lawfully collected, or that it is legally admissible.
6. **Which memo claim was real but overstated?**
   `hashlib.file_digest()` is a real Python standard-library function (added in Python 3.11), and MD5 is a real algorithm, but the memo overstates their legal/forensic sufficiency.
7. **Why are timestamps and access controls important?**
   They help establish when an event occurred, who accessed records, and whether unauthorized changes may have happened.

