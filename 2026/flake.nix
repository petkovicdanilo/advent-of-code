{
  description = "Advent of Code 2026";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.11";

  outputs = { nixpkgs, ... }:
    let
      pkgs = import nixpkgs { system = "x86_64-linux"; };
    in
    {
      devShells.x86_64-linux.default = pkgs.mkShell {
        packages = with pkgs; [
          (python3.withPackages (ps: [ ps.z3-solver ]))
          pyright
          ruff
        ];
        shellHook = ''
          export PATH="$PWD:$PATH"
        '';
      };
    };
}
