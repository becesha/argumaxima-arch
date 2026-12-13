#!/usr/bin/env bash
# SessionStart hook of a module with a Nix flake (cpp-lab): puts the flake's build environment
# into every Bash command of the session, however the session was started (desktop app, terminal).
# Usage: devshell-env.sh <flake folder>. Hooks run outside the sandbox, so it can reach the Nix
# daemon. Writes export and unset lines to $CLAUDE_ENV_FILE [doc: code.claude.com/docs/en/hooks].
# Stdout becomes session context: one line saying whether the toolchain is loaded.
# v2.1.2 (HR-001): passes every NIX_*/NIXPKGS_* variable of the shell (nixpkgs cmake finds
# packages through NIXPKGS_CMAKE_PREFIX_PATH), and drops build variables the host process
# carries (seen: NIX_CFLAGS_LINK=-L/usr/lib, PKG_CONFIG_PATH=/usr/lib/pkgconfig), so a build
# takes only the flake's libraries.
F=${1:?flake folder}
if [ ! -f "$F/flake.nix" ]; then
  echo "Records not found at $F: this session is not a Local session on ArguMaxima/modules/cpp-lab (a worktree, a cloud session or another folder). Tell Max to start a Local Code session on that folder; write nothing until then."
  exit 0
fi
if [ -z "${CLAUDE_ENV_FILE:-}" ]; then
  echo "Toolchain not loaded: CLAUDE_ENV_FILE is empty. Ask Max to open the shell: nix develop $F."
  exit 0
fi
HOSTVARS="NIX_CFLAGS_COMPILE NIX_CFLAGS_LINK NIX_LDFLAGS PKG_CONFIG_PATH CMAKE_PREFIX_PATH NIXPKGS_CMAKE_PREFIX_PATH CMAKE_INCLUDE_PATH CMAKE_LIBRARY_PATH CPATH LIBRARY_PATH"
UNSET=(); for v in $HOSTVARS; do UNSET+=(-u "$v"); done
OUT=$(env "${UNSET[@]}" nix develop "$F" --command bash -c 'export -p' 2>/dev/null) || {
  echo "Toolchain not loaded: nix develop $F failed. Ask Max to run it in a terminal and read the error."
  exit 0
}
SKIP='NIX_(PATH|REMOTE|LOG_FD|BUILD_TOP|BUILD_CORES|STORE|SSL_CERT_FILE|USER_PROFILE_DIR|PROFILES|CONF_DIR)'
{
  for v in $HOSTVARS; do echo "unset $v"; done
  printf '%s\n' "$OUT" \
    | grep -E '^declare -x (PATH|CMAKE_[A-Z_]*PATH|PKG_CONFIG[A-Z_]*|NIX_[A-Za-z0-9_]*|NIXPKGS_[A-Za-z0-9_]*|CC|CXX|AR|AS|LD|NM|RANLIB|STRIP|OBJCOPY|OBJDUMP|READELF|SIZE|STRINGS)=' \
    | grep -v -E "^declare -x $SKIP=" \
    | sed 's/^declare -x /export /'
} >> "$CLAUDE_ENV_FILE"
V=$(printf '%s\n' "$OUT" | grep '^declare -x PATH=' | sed 's/^declare -x PATH=//; s/"//g' | tr ':' '\n' | while read -r d; do [ -x "$d/g++" ] && "$d/g++" --version | head -1 && break; done)
G=$(printf '%s\n' "$OUT" | grep -q '^declare -x NIXPKGS_CMAKE_PREFIX_PATH=.*gtest' && echo ", GoogleTest visible to cmake" || echo ", GoogleTest NOT on the cmake path")
echo "Toolchain loaded from $F: ${V:-g++ not found on the flake PATH}$G"
