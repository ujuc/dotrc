# launch.sh — Build and run one binary of this workspace. Sourced by scripts/init-skill and scripts/validate-skill.
# Usage: launch <binary> [args...]

launch() {
  local bin="$1" tools_dir build_dir
  shift
  tools_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

  if ! command -v cargo >/dev/null 2>&1; then
    echo "error: cargo not found. Install Rust via rustup: https://rustup.rs" >&2
    exit 127
  fi

  # A sandbox can make the skill tree read-only; build in the temp directory then.
  build_dir="${tools_dir}/target"
  [ -e "${build_dir}" ] || build_dir="${tools_dir}"
  if [ -z "${CARGO_TARGET_DIR:-}" ] && [ ! -w "${build_dir}" ]; then
    export CARGO_TARGET_DIR="${TMPDIR:-/tmp}/skill-tools-target-$(id -u)"
    # cargo runs what it finds here, so refuse a directory another user planted in a shared /tmp.
    mkdir -m 700 "${CARGO_TARGET_DIR}" 2>/dev/null || true
    if [ -L "${CARGO_TARGET_DIR}" ] || [ ! -d "${CARGO_TARGET_DIR}" ] || [ ! -O "${CARGO_TARGET_DIR}" ]; then
      echo "error: unsafe or missing build directory: ${CARGO_TARGET_DIR}" >&2
      exit 1
    fi
  fi

  exec cargo run --manifest-path "${tools_dir}/Cargo.toml" --bin "${bin}" --quiet -- "$@"
}
