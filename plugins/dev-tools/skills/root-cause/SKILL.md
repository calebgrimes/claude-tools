---
name: root-cause
description: Find the cause of a fault before any fix. Use when the cause of a bug, a failed test, a failed scheduled job or a wrong result is not known, when a first fix did not work, or when the user says "stop guessing", "why does this keep happening", "it broke again" or "find the root cause". NOT for a fault with a clear cause and a one-line fix.
---

# Root cause

Find the cause first. Then fix it one time, at the source.
A fix without a known cause is a guess, and each guess hides the real fault more.

## Step 1: Collect the facts

Do not change any file in this step.

1. Read the full error text. Record the file, the line and the error code.
2. Make the fault occur again. Write the exact steps.
3. If you cannot make the fault occur again, collect more data. Do not guess.
4. Find what changed last: commits, settings, dependencies, the environment.
5. If the system has more than one part, record what goes into each part and what comes out.
   Run it one time. The records show which part fails. Examine only that part.
6. If a wrong value shows deep in the code, follow it back to the place that made it.

## Step 2: Compare with a version that works

1. Find a similar item in the same repo that works.
2. List each difference between the two, small ones also.
3. If the code follows a pattern from a reference, read the full reference first.

## Step 3: Test one cause

1. Write one sentence: "The cause is X, because Y."
2. Make the smallest change that can prove or disprove that sentence.
3. Change one thing only.
4. If the test disproves the sentence, undo the change. Then write a new sentence.
   Do not put a second fix on top of the first.
5. If you do not understand a part, say so. Do not pretend.

## Step 4: Fix and prove

1. Write a check that fails because of the fault. Use a test, or a short script if the repo has no tests.
2. Make one fix at the source of the fault. Do not add other improvements.
3. Run the check. It must pass now.
4. Run the other checks of the repo. They must still pass.
5. Report the cause, the fix and the last line of the check.

## The three-fix limit

Count each fix that did not work.

- After fix 1 or fix 2 fails: go back to Step 1 with the new facts.
- After fix 3 fails: stop. Do not try fix 4.

Three failed fixes show that the design is wrong, not that one more detail is wrong.
The signs are: each fix shows a new fault in a different place, or each fix needs a large rebuild.

Then tell the user in plain words:
1. What the three fixes showed.
2. Which design choice is the probable cause.
3. Two options, with your recommendation.

Put the question for the user at the end of the reply, on its own line.

## Stop signs

If one of these thoughts occurs, go back to Step 1:

- "It is probably X. I will fix that."
- "I will try this change and see."
- "I will make some changes and then run the tests."
- "I do not fully understand it, but this can work."
- "One more attempt."

## If there is no cause in the code

Some faults come from outside: a service that is not available, a timing fault, the environment.

1. Record what you examined.
2. Add the correct protection: a retry, a time limit or a clear error message.
3. Add a log line so that the next occurrence gives more facts.

Be careful: most "no cause" results come from an examination that stopped too early.

---
Adapted from the systematic-debugging skill of Superpowers v7.0.2 (github.com/obra/superpowers, commit 22f0b46).
MIT License, Copyright (c) 2025 Jesse Vincent. See LICENSE in this folder.
