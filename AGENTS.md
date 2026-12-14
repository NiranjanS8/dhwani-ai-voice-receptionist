# Working rules for Dhwani

1. **Verify SDK APIs before coding.** LiveKit Agents, Twilio/Exotel, Deepgram, Sarvam and ElevenLabs APIs change often. Read the current official docs (or fetch them) before writing integration code. Never guess method names from memory.
2. **One task = one small commit.** Conventional commit messages (`feat:`, `fix:`, `test:`, `docs:`, `chore:`). Keep messages to 1–2 lines maximum; never use a phase prefix.
3. **Tests first for business logic.** Booking, availability and time handling must have unit tests before the voice layer touches them.
4. **The LLM never touches the database directly.** It only calls the tools defined in section 4. All validation lives in the backend.
5. **All times are stored in UTC, displayed and spoken in `Asia/Kolkata`.** Never do timezone math in the prompt.
6. **No secrets in the repo.** Use `.env` (git-ignored) and maintain `.env.example`.
7. **Every phase ends with:** passing tests, updated docs, and a short entry in `docs/CHANGELOG.md`.
8. **If a requirement is ambiguous,** write the assumption in `docs/DECISIONS.md` (ADR style, a few lines) and continue. Do not stall.
9. **Do not add features outside the current phase.**
10. **Never log full phone numbers or medical details in plain text.** Mask to the last 4 digits.
11. **No hard-coded provider or model names** outside `agent/src/providers/` and the default config file. Everything else consumes an `AgentConfig` object (section 2.5).
12. **For any dashboard/UI work, follow `DESIGN.md`.** Do not accept component-library default styling.

