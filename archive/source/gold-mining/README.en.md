# Local mining routine sources

**English** | [Português (Brasil)](README.md)

This directory records the local mining extension to Age of AI. At that stage it was unpublished and absent from package 1.1.0; it later entered the complete installer. Base: Grille/Empire-Earth-Age-of-AI commit 772db66e123b97fc28ab66b9117756e6898ca398.

To rebuild on that revision, apply gold-mining-772db66.patch at source root, copy both C files from dll/ into matching paths and run original build.sh with 32-bit llvm-mingw and Python. Generators must produce cmd_verbs.h and other files; do not copy generated headers from another revision.

The patch includes execution points and per-player quota adoption in AI mining. New files integrate native gathering construction, recovery, mineral search and the goldmine test-pipe command. That command is a local test tool, not a normal game-menu option.

Derived code retains GPLv3 and upstream's additional permission; see [installer/LICENSE.txt](../../../installer/LICENSE.txt) and [installer/LICENSE-EXCEPTION.txt](../../../installer/LICENSE-EXCEPTION.txt). Full explanation: [chapter 17](../../../docs/en/17-mineracao-animada-e-recuperacao.md).

Local graphics databases and Advanced Mining limit 16 are also required. A DLL hook expands work-slot counting while preserving original mine geometry. Compiling the DLL alone does not reproduce databases. Installer 1.1.0 remains a preceding-stage record without this extension.
