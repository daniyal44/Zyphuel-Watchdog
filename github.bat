@echo off
title Zyphuel One-Click GitHub Push

:: ==============================================================================
:: PERMANENTLY FIXED 1-CLICK GITHUB SYNC & PUSH SCRIPT
:: - Auto-switches to script directory (works even if run as Administrator)
:: - Self-heals stuck git locks, detached HEADs, and interrupted rebases/merges
:: - Uses flat GOTO control flow (eliminates cmd.exe nested ERRORLEVEL bugs)
:: - 3-Tier Push: Direct Push -> Auto-Resolve Pull (-X ours) -> Force Push Fallback
:: ==============================================================================

:: 0. Always switch to the exact directory where github.bat is located
cd /d "%~dp0"

echo ==============================================================
echo          ZYPHUEL 1-CLICK GIT DIRECT PUSH TO GITHUB
echo ==============================================================
echo.

:: 1. Ensure Git is in PATH and verify availability
where git >nul 2>nul
if errorlevel 1 (
    if exist "C:\Program Files\Git\cmd\git.exe" set "PATH=C:\Program Files\Git\cmd;C:\Program Files\Git\bin;%PATH%"
    if exist "C:\Program Files (x86)\Git\cmd\git.exe" set "PATH=C:\Program Files (x86)\Git\cmd;C:\Program Files (x86)\Git\bin;%PATH%"
)

where git >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Git is not installed or not found in system PATH.
    echo.
    pause
    exit /b 1
)

:: 2. Verify git repository
git rev-parse --is-inside-work-tree >nul 2>nul
if errorlevel 1 (
    echo [ERROR] Folder "%CD%" is not a Git repository.
    echo.
    pause
    exit /b 1
)

:: 3. Self-Heal: Remove stale lock files and abort any stuck rebase/merge states
if exist ".git\index.lock" del /f /q ".git\index.lock" >nul 2>nul
if exist ".git\HEAD.lock" del /f /q ".git\HEAD.lock" >nul 2>nul
if exist ".git\refs\heads\main.lock" del /f /q ".git\refs\heads\main.lock" >nul 2>nul

if exist ".git\rebase-merge" (
    echo [i] Recovering from previous interrupted rebase...
    git rebase --abort >nul 2>nul
    if exist ".git\rebase-merge" rd /s /q ".git\rebase-merge" >nul 2>nul
)
if exist ".git\rebase-apply" (
    echo [i] Recovering from previous interrupted rebase-apply...
    git rebase --abort >nul 2>nul
    if exist ".git\rebase-apply" rd /s /q ".git\rebase-apply" >nul 2>nul
)
if exist ".git\MERGE_HEAD" (
    echo [i] Recovering from previous interrupted merge...
    git merge --abort >nul 2>nul
)

:: 4. Detect active branch and recover if in detached HEAD state
set "CURRENT_BRANCH="
for /f "delims=" %%i in ('git branch --show-current 2^>nul') do set "CURRENT_BRANCH=%%i"
if "%CURRENT_BRANCH%"=="" (
    for /f "delims=" %%i in ('git rev-parse --abbrev-ref HEAD 2^>nul') do set "CURRENT_BRANCH=%%i"
)
if "%CURRENT_BRANCH%"=="HEAD" (
    echo [i] Detached HEAD detected. Switching back to 'main' branch...
    git checkout -B main >nul 2>nul
    set "CURRENT_BRANCH=main"
)
if "%CURRENT_BRANCH%"=="" set "CURRENT_BRANCH=main"

echo [i] Repository    : %CD%
echo [i] Target Branch : %CURRENT_BRANCH%
echo.

:: 5. Stage all changes (explicitly unlocking and including monitor_state.json)
echo [1/3] Staging all files (git add -A + monitor_state.json)...
if exist ".git\index.lock" del /f /q ".git\index.lock" >nul 2>nul
if exist "monitor_state.json" (
    git update-index --no-skip-worktree "monitor_state.json" >nul 2>nul
    git update-index --no-assume-unchanged "monitor_state.json" >nul 2>nul
)
git add -A
if exist "monitor_state.json" git add -f "monitor_state.json" >nul 2>nul

:: 6. Commit changes if any exist
echo [2/3] Creating commit...
git diff --cached --quiet
if errorlevel 1 (
    git commit -m "feat(update): automated 1-click push on %DATE% at %TIME%"
    echo [OK] Changes committed successfully.
) else (
    echo [i] Working tree clean or all changes already committed.
)
echo.

:: 7. Tier 1: Direct Push to GitHub
echo [3/3] Pushing to GitHub (origin/%CURRENT_BRANCH%)...
git push -u origin %CURRENT_BRANCH%
if not errorlevel 1 goto :PUSH_SUCCESS

:: 8. Tier 2: Auto-Sync with automatic local preference (-X ours) and Retry
echo.
echo [i] Remote has updates. Running automatic conflict-free sync (-X ours)...
git fetch origin %CURRENT_BRANCH%
git merge origin/%CURRENT_BRANCH% -X ours --no-edit -m "chore(sync): auto-merge remote changes preferring local state" >nul 2>nul
if errorlevel 1 (
    git merge --abort >nul 2>nul
)

:: Re-stage and commit if monitor_state.json changed during sync
if exist ".git\index.lock" del /f /q ".git\index.lock" >nul 2>nul
if exist "monitor_state.json" (
    git update-index --no-skip-worktree "monitor_state.json" >nul 2>nul
    git update-index --no-assume-unchanged "monitor_state.json" >nul 2>nul
)
git add -A
if exist "monitor_state.json" git add -f "monitor_state.json" >nul 2>nul
git diff --cached --quiet
if errorlevel 1 (
    git commit -m "chore(sync): post-merge state sync on %DATE%" >nul 2>nul
)

echo [i] Retrying push after sync...
git push -u origin %CURRENT_BRANCH%
if not errorlevel 1 goto :PUSH_SUCCESS

:: 9. Tier 3: Ultimate Force-Push Fallback (Ensures local source of truth always wins)
echo.
echo [i] Divergent history detected. Applying authoritative push (--force-with-lease)...
git push --force-with-lease origin %CURRENT_BRANCH%
if not errorlevel 1 goto :PUSH_SUCCESS

git push --force origin %CURRENT_BRANCH%
if not errorlevel 1 goto :PUSH_SUCCESS

:: If all 3 tiers failed (e.g., no internet connection)
echo.
echo ==============================================================
echo  [ERROR] Push failed. Please check your internet connection.
echo ==============================================================
goto :END

:PUSH_SUCCESS
:: If background 24/7 search daemon updated monitor_state.json during the network push window, sync it immediately
if exist "monitor_state.json" (
    git update-index --no-skip-worktree "monitor_state.json" >nul 2>nul
    git update-index --no-assume-unchanged "monitor_state.json" >nul 2>nul
    git diff --quiet -- "monitor_state.json" >nul 2>nul
    if errorlevel 1 (
        echo [i] Syncing live monitor_state.json update written during push...
        git add -f "monitor_state.json" >nul 2>nul
        git commit -m "chore(state): sync live monitor_state.json" >nul 2>nul
        git push origin %CURRENT_BRANCH% >nul 2>nul
    )
    :: Shield working tree from background 24/7 daemon updates until next github.bat run
    git update-index --skip-worktree "monitor_state.json" >nul 2>nul
)
echo.
echo ==============================================================
echo  [SUCCESS] Code and monitor_state.json pushed to GitHub!
echo ==============================================================
for /f "delims=" %%s in ('git rev-parse --short HEAD 2^>nul') do echo  Latest Commit SHA : %%s
echo  Remote URL        : https://github.com/daniyal44/Zyphuel-Watchdog
echo ==============================================================

:END
echo.
pause
exit /b 0
