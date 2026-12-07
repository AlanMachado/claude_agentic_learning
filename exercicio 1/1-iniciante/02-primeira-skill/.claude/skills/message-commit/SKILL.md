----
name: message-commit
description: Generate a commit message in the conventional commits format based on the staged changes. Use when you need to create a commit message for your staged changes.
allowed-tools: Bash, Read, Grep
----

# Message Commit Skill

This Skill teachs Claude how to generate a commit message in the conventional commits format based on the staged changes in a Git repository.

# When to Use This Skill

Use this skill when you have changes staged in your Git repository and need to create a commit message that follows the conventional commmits format. You can invoke this skill manually with `/commit-message` or let Claude decide to use it base on the context of your request.

For example, you can ask:
- "Generate a commit message for my staged changes"
- "What should I write for my commit?"
- "Create a commit message for the changes I just staged"
- "I added my changes, create a commit message for me"

# Commit Message Format

The commit message should follow the conventional commits format:

```
<task_identifier>:<title>
 - <summary>
 - <staged files diff>
```

Where:
 - `<task_identifier>` is capture using the output of the command `git branch --show-current` or the an identifier provided by the user.
 - `<title>` is a short text that describe the feature or fix, or a title provided by the user.
 - `<summary>` is a description of the changes made, written in the imperative mode, and should be no longer than 72 characters.
 - `<staged files diff>` is the output of the command `git diff --staged`, which shows the changes that have been staged for commit.

# Quality Checklist

Before create the commit message checks the following:
- [ ] The branch is not develop or main, it it is then abort the commit message generation and inform the user that they should not commit directly to develop or main.
- [ ] The staged changes are not empty, if they are then abort the commit message generation and inform the user that there are no changes staged for commit.
- [ ] The branch name is following the pattern `feature/<task_identifier>` or `bugfix/<task_identifier>`, if it is not then abort the commit message generation and inform the user that they should follow the branch naming convention.
- [ ] The task identifier is in the following pattern: `ABC-123`, where `ABC` is the project code and `123` is the task number, if it is not then abort the commit message generation and inform the user that they should follow the task identifier naming convention.
- [ ] Check if there is any file with environmental variables or secrets staged or hidden directories, if there is then abort the commit message generation and inform the user that they should not commit files with environmental variables or secrets or hidden directories.

# Dos and Don'ts

❌ **Don't:**
- Commit directly to develop or main branches.
- Commit without staged changes.
- Commit without following the branch naming convention.
- Commit with an invalid task identifier.
- Commit without a title and a summary.
- Commit files that have enviromental variables or secrets. 
- Commit hidden directories.

✅ **Do:**
- Follow the conventional commits format.
- Use the output of `git diff --staged` to generate the commit message.
- Summarize the changes in a concise message.
- Create a title short that resembles what the change is.
- Follow the branch name convention.