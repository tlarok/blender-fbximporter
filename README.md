# blender-fbximporter

Blender addon for creating a Havok scene file (`.hkt`) with everything needed to set up cloth physics for FromSoftware games.

It also supports animation. This works as an exporter, but it's not tested in the game.

**[Open the guide](https://tlarok.github.io/blender-fbximporter/)**

## Supported games

* Bloodborne
* Dark Souls III
* Elden Ring
* Elden Ring Nightreign

## Requirements

* [Blender](https://www.blender.org/download/) 3.2 or newer
* [Visual C++ Redistributable for Visual Studio 2012](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#visual-studio-2012-vc-110)
* [Resources](https://drive.google.com/file/d/190iheSf0UHfU0XdSG0hd7ueUEtLxtpyP/view), with the Havok installer and the new DLL

## tools you'll use during creating cloth sim.

* [WitchyBND](https://github.com/ividyon/WitchyBND/releases/tag/3.0.1.0), to unpack and pack the `.dcx`
* [FbxImporter](https://github.com/The12thAvenger/FbxImporter/releases/tag/v1.12.0), to import the model into the `.flver`

Only for Dark Souls III and Bloodborne:

* [DS3HavokConverter](https://github.com/The12thAvenger/DS3HavokConverter/releases/tag/v1.1)
* [hkxpack](https://discord.com/channels/529802828278005773/529900741998149643/1187076379116839033) for Dark Souls III
* [hkxpackbb](https://discord.com/channels/529802828278005773/529900741998149643/699509305929629849) for Bloodborne


The hkxpack and hkxpackbb links only work after you join the [?ServerName?](https://discord.gg/emk4E6ny) Discord server.

After installing the addon, open its settings and choose `hctStandAloneFilterManager.exe` from your Havok folder in **Filter Manager**.

## Download

Get the addon from [Releases](https://github.com/tlarok/blender-fbximporter/releases).

## Help

Ask on the [?ServerName?](https://discord.gg/emk4E6ny) Discord server. Feel free to ping me there, my name is `Tlarok`.
