# Installation and first launch

> This page records an earlier Workbench edition. [Current software and guides](https://github.com/hbanks87/signalbarn) · [Upgrade instructions](https://github.com/hbanks87/signalbarn/blob/v13.0.0/docs/UPGRADE.md)

## Public Alpha 12.1.0

Use Windows x64. The ZIP includes Python 3.11 with Tcl/Tk. Finish recording and analysis before changing versions. Keep your settings, study folders, shared Zuna setup and previous installation in place while you check the new copy.

**Choose your route.** Use the named ZIP below for a new PC. If you already use a Public build with the signed updater, go to [Update an existing Public installation](#update-an-existing-public-installation). You can try the new examples without a headset, film collection, API key or reconstruction environment.

### New installation

1. Download [`PRAYCG_Workbench_Public_Alpha_12_1_0.zip`](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip) and the [SHA-256 checksum](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip.sha256). Choose the named application ZIP under release assets. GitHub’s automatic source archives contain the repository snapshot.
2. In PowerShell, open the download folder and check the ZIP.

   ```powershell
   Get-FileHash -Algorithm SHA256 .\PRAYCG_Workbench_Public_Alpha_12_1_0.zip
   ```

   Expected size is **169,848,666 bytes**. The SHA-256 value should match `2b394ec0f52eef7295f86b0b7501b588daecd7e5a763e54f3c0545f454061529`. Letter case is immaterial. If the value differs, stop and download again.
3. Extract the complete archive to a new writable local folder. Open the extracted `PRAYCG_Workbench_Public_Alpha_12_1_0` folder. Leave earlier versions separate.
4. Open **INSTALL.bat** and choose **Offline study tools only** for the guided tour or **Workbench** for full setup, including Live Monitor, connectors and LabRecorder 1.19.0. Click **Install selected**. Full setup downloads dependencies. Some equipment requires its own driver or vendor software.
5. Close setup and open **START_PRAYCG.bat**. Confirm the version, selected workspace, recording destination and external application paths before opening a study.

The recorder setup accepts an existing verified 1.19.0 installation. If a recorder download is unavailable, place the original [upstream Windows ZIP](https://github.com/labstreaminglayer/App-LabRecorder/releases/download/v1.19.0/LabRecorder-1.19.0-Win_x86_64.zip) beside **INSTALL** and retry. Keep any unverified copy for review. Other dependencies can require network access. Follow the [off-body bench guide](cerelog-bench.md) before using the joint recorder.

### Update an existing Public installation

Open **Settings → Updates → Check for updates**. Review the offered Public version, choose **Download & prepare update**, then **Update and restart** when no jobs are active. Verify the workspace and paths after restart. The updater also offers **Restore previous version**.

For a local update, save the [signed update file](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A12.1.0/PRAYCG_Workbench_Public_Alpha_12_1_0.zip.update.json) beside the matching ZIP with both filenames unchanged. Choose **Import signed update ZIP** and select the ZIP. The checksum alone cannot authorize an update. If verification fails, keep the existing installation and consult [troubleshooting](troubleshooting.md).

**Compact Cerelog users** should keep the prior installation with its plans and review a fresh profile before recording. The compact live connector expects `CERELOG_V1_EMG3_EOG2_ALS1_1K_US2`. The installer leaves firmware alone. The [US2 firmware kit](../../hardware/cerelog-emg-als/compact-us2/README.md) is separate. See [two-board checks](cerelog-bench.md).

### First check without equipment

Select **Protocol Atlas → Guided tour**. Reopen both attempts in **Saved studies**. Look for the injected P3 effect in the first result and insufficient support in the flat control. [Explore guided studies](benchmarks.md).

After installing the Workbench, reopen **INSTALL**, select **Create synthetic example** and choose a writable parent folder. Read `START_HERE.txt`, then inspect both generated runs in Analysis Forge. Look for the known 10 Hz component and the explicit unavailable estimate on the shorter run. For a display test, open **Live Monitor & Offline Replay → EMG Monitor → Synthetic demo** and zoom into the 20 ms burst.

### Optional components

Reopen **INSTALL** to select the [seven-film collection or original Lantern Bridge](../../examples/stimulus-masters/README.md). The installer uses pinned sources. The linked catalog retains the original companion downloads. Review each film’s terms and complete stimulus preparation before use. Zuna, additional signal tools and event validation are separate choices in setup. Retain an existing shared Zuna installation and confirm its path before considering a new install.

[Features](features.md) · [Study workflow](workflow.md) · [Hardware and recording](hardware-support.md) · [Troubleshooting](troubleshooting.md) · [Release history](../../docs/release-history/README.md)

### Check the installation

From the extracted application folder, these checks report the installed components without downloading new ones.

```powershell
.\INSTALL.bat --check-only
.\START_PRAYCG.bat --check-only
```

If a component is missing, reopen **INSTALL**, review **Details** and repair that component. Some runners also require PsychoPy, device drivers or a vendor application. Verify their paths in Settings. Keep existing study output outside the new application folder.

## Earlier installation guides

- <a id="public-alpha-11182"></a>[Public Alpha 11.18.2](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.18.2/INSTALLATION.md)

- <a id="public-alpha-11170"></a>[Public Alpha 11.17.0](https://github.com/hbanks87/praycg-open/releases/download/PRAYCG_Workbench_Public_A11.17.0/INSTALLATION.md)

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
