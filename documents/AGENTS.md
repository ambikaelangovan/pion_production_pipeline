# Codex Agent Guidelines

## Login-node safety

- Never run a command on the login node that is expected to take more than 30 seconds on a single CPU core.
- Before running potentially expensive work, use an appropriate batch, interactive-compute, or scheduler allocation instead of the login node.

## Conda

- Never run `conda init`.
- Conda is provided by the `miniforge3` module. Load that module whenever Conda is needed:

  ```bash
  module load miniforge3
  eval $(conda shell.bash hook)
  ```

- Use `eval $(conda shell.bash hook)` to enable Conda for the current shell; do not modify the user's shell startup files (including `.bashrc`).

## Prompt and action log

- Maintain `prompt_action_log.md`.
- Add an entry whenever the user makes a request and whenever the agent makes a change. If a request results in several changes, record both the request and a concise summary of the completed changes.
- Every entry must include the date, the model version, and a brief description of the prompt or action. Use the most specific model identifier available; if only the model family is known, record that fact rather than guessing a more specific version.
- Do not place secrets, credentials, or sensitive data in the log.

## README maintenance

- Update `README.md` automatically when a change affects installation, environment setup, dependencies, configuration, commands, workflows, outputs, or user-visible behavior.
- Keep README changes focused and accurate. Do not make unrelated documentation edits when no README update is warranted.
