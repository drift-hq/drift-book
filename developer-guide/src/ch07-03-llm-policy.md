# The LLM Policy

Drift's policy on AI-assisted contributions is written down in `LLM_POLICY.md`. This chapter summarises it. **Read the original before contributing**, since it is the authority.

## The principle

> You may use LLMs, but you can't let them do the whole job.

LLMs are fine for boilerplate, explaining an unfamiliar API, debugging help, or a rough first draft that you then rewrite. They are **not** fine for generating an entire pull request (code, tests or description) and submitting it as is.

## The rules

| Rule | In practice |
| --- | --- |
| **Review everything** | Read every line the tool produced. Build it, run it, test it yourself. Remove anything you do not understand. |
| **Disclose it** | Say in the pull request which tool you used and what for; the template has a section. If you did not use one, say so. Being upfront is never held against you. |
| **Explain your changes** | If the maintainer asks why something works as it does, "the LLM wrote it" is not an answer. |
| **Write your own words** | Pull request descriptions, issues and comments must be yours. Short and a bit messy is preferred over polished generated text. Using a tool to *translate* your own words is fine, but include the original text too. |
| **Keep it small** | Large generated diffs, mass renames and drive-by cleanups will be closed. |

## The template's boxes

The pull request template has three choices:

* I did not use AI for this PR
* I used AI, and I have read, understood and tested every line
* I completely used AI for this PR

followed by a line for the tool and what it was used for, for example *"Claude: drafted the search parser; I rewrote the error handling"*.

## Why the policy exists

The policy lists its reasons: LLM writing is long and padded; LLM analysis of issues is often confidently wrong; unreviewed code calls functions, crates or flags that do not exist or quietly does not build; generated pull requests are a bigger chore to review and their authors struggle to address comments; the low effort barrier produces overly complex solutions to problems nobody has, and the same applies to generated tests, which tend to be verbose, repetitive and to test trivially true things. The maintainer wants contributors who understand the codebase.

## What gets closed

Pull requests that do not build, were clearly never run, contain undisclosed LLM use, or whose author cannot explain them will be closed.
