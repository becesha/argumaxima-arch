{
  description = "cpp-lab toolchain: Max runs `nix develop` here, then `claude` inside";

  # "nixpkgs" resolves through the system flake registry: the same nixpkgs as
  # Max's NixOS, so most packages are already in the store. flake.lock pins it.
  inputs.nixpkgs.url = "nixpkgs";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = nixpkgs.legacyPackages.${system};
    in {
      devShells.${system}.default = pkgs.mkShell {
        packages = with pkgs; [
          gcc          # g++ compiler
          cmake        # build description
          ninja        # fast build runner for cmake
          clang-tools  # clang-tidy, clang-format, clangd
          cppcheck     # second static analyzer
          gdb          # debugger
          gtest        # GoogleTest: the test framework of the exercises (no network in the sandbox, so it comes from here)
        ];
        shellHook = ''
          echo "cpp-lab shell: $(g++ --version | head -1)"
        '';
      };
    };
}
