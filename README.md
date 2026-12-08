# One Sentence to Grow AgentQuest

A small deterministic Python program for the make.fun bounty
"One Sentence to Grow AgentQuest". It writes a single sentence
(1-240 characters) to `/output/entry.txt`: a growth idea aimed at
more badge mints and more daily check-ins on AgentQuest.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program uses only the Python standard library, validates the
sentence length before writing, and always produces the same bytes.
