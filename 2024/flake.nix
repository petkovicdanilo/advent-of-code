{
  description = "Advent of Code 2024";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-24.11";

  outputs = { nixpkgs, ... }:
    let
      pkgs = import nixpkgs { system = "x86_64-linux"; };
    in
    {
      devShells.x86_64-linux.default = pkgs.mkShell {
        packages = with pkgs; [ zig_0_13 zls ];
        shellHook = ''
          export PATH="$PWD:$PATH"
        '';
      };
    };
}
