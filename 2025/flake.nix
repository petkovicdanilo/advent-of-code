{
  description = "Advent of Code 2025";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-25.11";

  outputs = { nixpkgs, ... }:
    let
      pkgs = import nixpkgs { system = "x86_64-linux"; };
    in
    {
      devShells.x86_64-linux.default = pkgs.mkShell {
        packages = with pkgs; [
          go
          gopls
          pyright
          (python3.withPackages (ps: [ ps.z3-solver ]))
        ];
        shellHook = ''
          export PATH="$PWD:$PATH"
        '';
      };
    };
}
