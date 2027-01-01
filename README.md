Tell me thanks. 😊
<p><a href="https://github.com/sponsors/Gh0StCK"><img src="https://raw.githubusercontent.com/Gh0StCK/SimpleTabs/2f9604617e55f92054c161cd3006f90080cd0a44/.github/sponsor-button.svg" alt="Sponsor on GitHub" width="182" height="42"></a></p>

# ActionRecorder (Fork)

**ActionRecorder** is a Blender add-on that allows you to **record**, **edit**, and **replay** sequences of operators as reusable **actions (macros)**.  
It helps automate repetitive workflows by turning complex multi-click operations into **single-button actions**.

This repository is an **unofficial fork** of the original add-on by **InamuraJIN** and **RivinHD**.  
All credits for the concept, design, and core implementation belong to them.  
This fork includes **small functional tweaks**, **minor improvements**, and several **behavior fixes**, while maintaining full compatibility with the original project.

---

## ✨ Key Features

### 📌 Record Actions (Macros)
Capture sequences of Blender operators (including settings) and save them as named actions.

### 🧩 Local & Global Libraries
- **Local actions** — stored inside the `.blend` file  
- **Global actions** — shared across all Blender projects  

### 🗂️ Categories & Organization
- Group actions into categories  
- Reorder actions  
- Move actions between categories  
- Quickly switch setups  

### 🎯 Playback & Execution Options
- Run the entire action with a single click  
- Execute individual steps  
- Control property replay mode  
- Configure how values reset or persist  

### ⌨️ Keymap & Menu Integration
- Add hotkeys for actions  
- Access actions from 3D View menus and pie menus  
- Optional: “Copy to ActionRecorder” in the right-click context menu  

### 📤📥 Import / Export
- Export global actions to a file  
- Import actions between machines or share with teammates  

### 🧱 Advanced Property Support
Correct handling of complex Blender datatypes:
- vectors  
- matrices  
- colors  
- nested properties  

---

## 🧩 Blender Compatibility

The extension package requires Blender 4.2 or newer. The legacy add-on declares Blender 3.3.12 as its minimum. These are metadata thresholds, not a guarantee of compatibility with every Blender release.

The optional update check uses this fork's `download_file.json`. Updates to the extension package are installed manually. If migrating from a legacy installation, export your global actions first and import them after enabling the extension. Extension data uses Blender's user directory.

## 🔧 About This Fork

This repository:

- preserves the original architecture and logic of **ActionRecorder**  
- applies **minor functional enhancements**  
- includes **small bugfixes** and **quality-of-life adjustments**  
- stays close to upstream for easy diffing and future merging  

See the commit history for detailed changes.

---

## 🙌 Credits

**Original Authors:**  
- **InamuraJIN**  
- **RivinHD**

**Fork Maintainer:**  
- **gh0stck**

## Installation from source (4.1.3)

Use Blender 4.2.0 or newer for the extension package. From the `ActionRecorder/` subdirectory, build the ZIP with `blender --command extension build`. The archive must contain `blender_manifest.toml` and `__init__.py` at its root. Choose **Install from Disk** in Blender's preferences. Disable the legacy copy before enabling the extension.

Check the version inside the package before installing. [Release archives](https://github.com/Gh0StCK/Action-Recorder/releases) may contain an earlier version than this branch.
