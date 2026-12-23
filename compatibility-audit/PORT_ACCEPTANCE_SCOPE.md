# Port acceptance scope — user decision 2026-12-23 15:10 local

- Primary goal: полноценный игровой вариант OP-2.2 на IX-Ray, новая кампания, корректное прохождение сюжета и всех важных механик.
- Explicitly out of scope: importing old original OP-2.2 `.sav` files, original legacy OP save ABI. Do not spend development effort on this. New IX-Ray `.scop` saves and loads throughout campaign are essential. Existing IX test `.scop` may be used for regression checks only.
- Final standalone `bin` should consist of IX-Ray engine and its verified dependencies. During actual wave3 run, 26 loaded modules from `bin_ixray_wave3`, 0 from original DEV `bin`; original bin remains reference/backup during development, not runtime dependency. Final release only after gameplay QA.
- Main installation untouched; DEV is disposable testing copy authorized for changes. User controls Git/Fork commits, pushes and PR, assistant edits local files only.
- Never bypass quest logic to claim playability. Distinguish runtime PASS from static candidate, model test, and partial natural event/quest tests. User wants use of five real internal agents in parallel; root verifies patch chain, integrates, builds and tests. No separate Codex chats.
