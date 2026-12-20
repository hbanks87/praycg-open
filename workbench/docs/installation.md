# Installation and first launch

## Public Alpha 11.17.0

Use native Windows Python 3.11 with Tcl/Tk. Keep your studies, settings and any shared Zuna folder outside the application directory. Finish recordings and analysis jobs before changing versions. Keep the previous installation until you have checked the new one.

### New installation

1. Download [`PRAYCG_Workbench_Public_Alpha_11_17_0.zip`](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/PRAYCG_Workbench_Public_Alpha_11_17_0.zip) and the [SHA-256 checksum](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/PRAYCG_Workbench_Public_Alpha_11_17_0.zip.sha256). Choose the named application ZIP under release assets. GitHub’s automatic source archives contain the repository snapshot.
2. In PowerShell, open the download folder and check the ZIP.

   ```powershell
   Get-FileHash -Algorithm SHA256 .\PRAYCG_Workbench_Public_Alpha_11_17_0.zip
   ```

   Expected size is **48,722,125 bytes**. The SHA-256 value should match `f7dcbd1c35cd345244cb423fb5c88b89000db11e2aae33fbb4a730ee1f047702`. Letter case is immaterial. If the value differs, stop and download again.
3. Extract the complete archive to a new writable local folder. Open the extracted `PRAYCG_Workbench_Public_Alpha_11_17_0` folder. Leave earlier versions separate.
4. Run the outer `INSTALL.bat`. Allow time and network access for dependency installation. Check the installer output for failures in the main application, monitor or connectors before continuing.
5. Run `START.bat`. Confirm the version, selected workspace, recording destination and external application paths before opening a study.

### Update an existing Public installation

Open **Settings → Updates → Check for updates**. Review the offered Public version, choose **Download & prepare update**, then **Update and restart** when no jobs are active. Verify the workspace and paths after restart. The updater also offers **Restore previous version**.

For a local update, save the [signed update file](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/PRAYCG_Workbench_Public_Alpha_11_17_0.zip.update.json) beside the matching ZIP with both filenames unchanged. Choose **Import signed update ZIP** and select the ZIP. The checksum alone cannot authorize an update. If verification fails, keep the existing installation and consult [troubleshooting](troubleshooting.md).

### First check without equipment

Run `CREATE_SYNTHETIC_EXAMPLE.bat` and choose a writable parent folder. Read `START_HERE.txt`, then inspect both generated runs in Analysis Forge. Look for the known 10 Hz component and the explicit unavailable estimate on the shorter run. For a display test, open **Live Monitor & Offline Replay → EMG Monitor → Synthetic demo** and zoom into the 20 ms burst.

### Optional components

Run `INSTALL_STIMULUS_PACKAGE.bat` only if you want the [seven-film collection or original Lantern Bridge](../../examples/stimulus-masters/README.md). The installer uses pinned sources. The release includes matching downloads. Review each film’s terms and complete stimulus preparation before use. Zuna, additional signal tools and event descriptions have separate installers. Retain an existing shared Zuna installation and confirm its path before considering a new install.

[Features](features.md) · [Study workflow](workflow.md) · [Hardware and recording](hardware-support.md) · [Troubleshooting](troubleshooting.md) · [Release history](../../docs/release-history/README.md)

## Earlier installation guides

- <a id="public-alpha-11160"></a>[Public Alpha 11.16.0](https://github.com/hbanks87/praycg-open/blob/3bee2bea397239f58e32c0876128382474ae1a15/workbench/docs/installation.md)

- [Public Alpha 11.15.0](https://github.com/hbanks87/praycg-open/blob/61335d6d9a7151bd1245b1dabc92eee3f65fae1a/workbench/docs/installation.md)

- <a id="public-alpha-11140"></a>[Public Alpha 11.14.0](https://github.com/hbanks87/praycg-open/blob/368e052a62c5b0cf1e02aeca8d41443ec27ee34c/workbench/docs/installation.md#public-alpha-11140)

- <a id="public-alpha-11131"></a>[Public Alpha 11.13.1](https://github.com/hbanks87/praycg-open/blob/9f5e3be3e3dc4d36594cb04f2ed01c139030930d/workbench/docs/installation.md#public-alpha-11131)

- <a id="public-alpha-11130"></a>[Public Alpha 11.13.0](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#public-alpha-11130)
- <a id="preserved-public-alpha-11120-installation"></a>[Public Alpha 11.12.0](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#preserved-public-alpha-11120-installation)
- <a id="preserved-public-alpha-11101-installation"></a>[Public Alpha 11.10.1](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#preserved-public-alpha-11101-installation)
- <a id="preserved-public-alpha-1192-installation"></a>[Public Alpha 11.9.2](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#preserved-public-alpha-1192-installation)
- <a id="preserved-alpha-1054-installation"></a>[Alpha 10.5.4](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#preserved-alpha-1054-installation)
- <a id="before-you-begin"></a>[Before you begin](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#before-you-begin)
- <a id="install-the-components"></a>[Install the components](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#install-the-components)
- <a id="first-launch-and-upgrade"></a>[First launch and upgrade](https://github.com/hbanks87/praycg-open/blob/4d6bbc7a305566d9eac0f5b314edbbb1d547d2c5/workbench/docs/installation.md#first-launch-and-upgrade)
