# Символы для текущей сборки IX-Ray: потенциально без перекомпиляции

Проверено 23.12.2026.

- Оригинальный CI [Build engine #14977, commit ebfe245](https://github.com/ixray-team/ixray-1.6-stcop/actions/runs/50899052576) завершился успешно. Артефакт **engine-symbols-windows-2022-x64-RelWithDebInfo-ebfe2458295a73b4e3e1c011576a5f621f629ce4**, ID `17480484328`, 151 746 588 байт, не просрочен.
- SHA256 ZIP: `ae7681f9de9364ad89e2c7d81a846b7e5460ac6272bd916f4d4345330fb40083`.
- [Workflow этого commit](https://github.com/ixray-team/ixray-1.6-stcop/blob/ebfe2458295a73b4e3e1c011576a5f621f629ce4/.github/workflows/build-engine.yml#L1255-L1286) публикует SoC-пакет из бинарников RelWithDebInfo. Символы этого же job выгружаются отдельно. Это хороший кандидат для текущих DLL, но не доказательство точного совпадения.
- Публичный GitHub API подтвердил наличие архива; анонимная загрузка вернула HTTP 401. Не извлекал токены и не менял аккаунт. Скачать через уже авторизованный GitHub (ссылку на CI, вкладка Artifacts) или одобренный Codex доступ. Положить ZIP в `.local/upstream-symbols/relwithdebinfo.zip` в репозитории. Не включать PDB/ZIP в Git.

## Проверка

`PDB_IDENTIFIERS.json` содержит RSDS CodeView GUID и age пяти текущих PE-модулей из bin_ixray. Например, `xrGame.dll`: `74710a2b-3ef0-4937-a830-3c9a42bd64fc`, age 1.

```powershell
python tools/verify_pdb_archive.py .local/upstream-symbols/relwithdebinfo.zip
python tools/verify_pdb_archive.py .local/upstream-symbols/relwithdebinfo.zip --extract
```

Сценарий проверяет SHA256 официального ZIP, читает MSF7 PDB Info Stream и сравнивает GUID/age каждого модуля; извлекает исключительно совпадающие PDB в `.local/symbols` (не разворачивает произвольное содержимое архива). Синтетический тест парсера прошёл. Реальный архив не получен, соответствие пока не проверено. Если PDB совпали, C++ stack можно символизировать отладчиком без предварительной полной пересборки. Сборка всё равно нужна для собственных C++ правок.


