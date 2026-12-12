#!/usr/bin/env python3
"""Validate shared pull-request metadata using Python 3.10 or newer.

The implementation uses only the Python standard library. Product copies receive
repository defaults during synchronization and can override them explicitly.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


DEFAULT_REPOSITORY_ID: str | None = 'bop-web'
DEFAULT_ALLOWED_PREFIXES: tuple[str, ...] = ('WEB', 'DEVOPS', 'QA', 'DOCS')

DEPENDABOT_AUTHOR = "dependabot[bot]"
BRANCH_PATTERN = re.compile(r"^(feature|fix|chore)/[a-z0-9]+(?:-[a-z0-9]+)*$")
COMMIT_SUBJECT_PATTERN = re.compile(
    r"(?:feat|fix|chore|refactor|docs|test|build|ci|perf)(?:\([^()\r\n]+\))?!?: [^\s\r\n][^\r\n]*"
)
GIT_REVERT_SUBJECT_PATTERN = re.compile(r'Revert "[^\r\n]+"')
GIT_REVERT_TRAILER_PATTERN = re.compile(
    r"^This reverts commit [0-9a-fA-F]{40}"
    r"(?:\.|, reversing\nchanges made to [0-9a-fA-F]{40}\.)$",
    re.MULTILINE,
)
CYRILLIC_PATTERN = re.compile(r"[А-Яа-яЁё]")
PREFIX_PATTERN = re.compile(r"^[A-Z][A-Z0-9-]*$")
TITLE_PREFIX_PATTERN = re.compile(r"\[([^]]+)\]")


def validate_title(title: str, allowed_prefixes: tuple[str, ...]) -> list[str]:
    prefixes: list[str] = []
    end = 0
    while True:
        prefix_start = end
        if prefixes:
            while prefix_start < len(title) and title[prefix_start].isspace():
                prefix_start += 1
        match = TITLE_PREFIX_PATTERN.match(title, prefix_start)
        if match is None or not PREFIX_PATTERN.fullmatch(match.group(1)):
            break
        prefixes.append(match.group(1))
        end = match.end()

    if not prefixes or len(prefixes) > 2:
        return ["PR title must start with one or two allowed prefixes"]
    if len(prefixes) != len(set(prefixes)):
        return ["PR title prefixes must be distinct"]
    disallowed = [prefix for prefix in prefixes if prefix not in allowed_prefixes]
    if disallowed:
        return [f"PR title uses disallowed prefix: {disallowed[0]}"]
    if end >= len(title) or not title[end].isspace() or not title[end:].strip():
        return [
            "PR title must include whitespace and a non-empty description "
            "after the prefix block"
        ]
    return []


def is_valid_commit_message(message: str) -> bool:
    subject, _, body = message.partition("\n")
    is_native_revert = bool(
        GIT_REVERT_SUBJECT_PATTERN.fullmatch(subject)
        and GIT_REVERT_TRAILER_PATTERN.search(body)
    )
    return bool(
        (COMMIT_SUBJECT_PATTERN.fullmatch(subject) or is_native_revert)
        and not CYRILLIC_PATTERN.search(message)
    )



def read_commit_messages(path: Path) -> list[str]:
    try:
        serialized = path.read_bytes()
    except OSError as error:
        raise ValueError(f"Cannot read commit messages file: {path}") from error

    messages = serialized.split(b"\0")
    if messages and messages[-1] == b"":
        messages.pop()

    return [
        message.decode("utf-8", errors="surrogateescape")
        for message in messages
    ]

def validate_pr_policy(
    author: str,
    head_branch: str,
    title: str,
    body: str,
    commit_messages: list[str],
    allowed_prefixes: tuple[str, ...],
    skip_branch_validation: bool = False,
) -> list[str]:
    if author == DEPENDABOT_AUTHOR:
        return []

    errors = validate_title(title, allowed_prefixes)

    if skip_branch_validation and head_branch != "develop":
        errors.append(
            "Skip branch validation is allowed only when head branch is develop"
        )
        skip_branch_validation = False

    if not skip_branch_validation and not BRANCH_PATTERN.fullmatch(head_branch):
        errors.append(
            "Branch name must use feature/, fix/, or chore/ with lowercase kebab-case"
        )
    if not CYRILLIC_PATTERN.search(body):
        errors.append("PR description must contain Russian text (Cyrillic characters)")
    for message in commit_messages:
        if not is_valid_commit_message(message):
            errors.append(f"Invalid commit message: {message.split(chr(10), 1)[0]}")
    return errors


def parse_args(arguments: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate shared pull-request policy.")
    parser.add_argument("--repo-id", default=DEFAULT_REPOSITORY_ID)
    parser.add_argument("--allowed-prefix", action="append")
    parser.add_argument("--author", required=True)
    parser.add_argument("--head-branch", required=True)
    parser.add_argument(
        "--skip-branch-validation",
        action="store_true",
        help="Skip only branch-name validation for a trusted promotion pull request.",
    )
    parser.add_argument("--title", required=True)
    parser.add_argument("--body", required=True)
    parser.add_argument("--commit-messages-file", type=Path)
    args = parser.parse_args(arguments)
    if args.repo_id is None:
        parser.error("--repo-id is required when no synchronized default is available")
    if args.allowed_prefix is None:
        args.allowed_prefix = list(DEFAULT_ALLOWED_PREFIXES)
    if not args.allowed_prefix:
        parser.error(
            "--allowed-prefix is required when no synchronized defaults are available"
        )
    invalid_prefixes = [
        prefix
        for prefix in args.allowed_prefix
        if not PREFIX_PATTERN.fullmatch(prefix)
    ]
    if invalid_prefixes:
        parser.error(
            f"invalid --allowed-prefix value: {invalid_prefixes[0]}"
        )

    if len(args.allowed_prefix) != len(set(args.allowed_prefix)):
        parser.error("--allowed-prefix values must be distinct")

    return args


def main(arguments: list[str] | None = None) -> int:
    args = parse_args(arguments)
    try:
        commit_messages = (
            read_commit_messages(args.commit_messages_file)
            if args.commit_messages_file is not None
            else []
        )
    except ValueError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 2

    errors = validate_pr_policy(
        args.author,
        args.head_branch,
        args.title,
        args.body,
        commit_messages,
        tuple(args.allowed_prefix),
        skip_branch_validation=args.skip_branch_validation,
    )
    for error in errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"[{args.repo_id}] pull-request metadata is valid")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
