# Troubleshooting

Back to [Blender](index.md), [Flver](flver.md) or [Havok](havok.md)

## Blender

### Save the .blend file first

The addon needs a saved `.blend` file, because it puts its files next to it. Save it and try again.

### Exported, but the Filter Manager path is not set

Your FBX was exported, but the addon doesn't know where the Filter Manager is. Choose `hctStandAloneFilterManager.exe` in the addon's settings, see [Set up the addon](index.md#set-up-the-addon). Then press **Open Scene**.

### FBXImporter.exe failed

Install the **Visual C++ Redistributable for Visual Studio 2012** from [Downloads](index.md#downloads) and export again.

### File was missing, export again

There is no exported scene yet. Press **Export** first, **Open Scene** only opens the last export.

## Filter Manager

### The filter list is empty

Close the Filter Manager, press **Create HKO** in Blender and then **Open Scene**.

### There is no Cloth tab, or it's red

Havok is not installed correctly or a step was missed. Go back to [Install Havok](index.md#install-havok) and repeat it carefully, including the correct keys and the `.dll`.

### Run Configuration gives an error, or nothing is exported

The meshes in Havok and in your `.flver` don't match. Check these:

1. **Transform:** the one in the addon's settings and the one in FbxImporter have to match, see [Transform](flver.md#transform). If you change it in the addon, press **Create HKO** again.
2. **Applied transforms:** in Blender, select the display meshes and the armature and use **Object -> Apply -> All Transforms**.
3. **Same meshes:** the `.flver` needs the meshes from your last export. If you changed a mesh after that, export again and import it into the `.flver` again.
4. **Location:** save the file in the folder your FBX is in, Havok can't write it anywhere else.

### The cloth lies down or is mirrored

The **Transform** in the addon's settings doesn't match the FBX you imported, see [Prepare the armature and mesh](index.md#prepare-the-armature-and-mesh). Change it, press **Create HKO** and then **Open Scene**.

## In the game

### The cloth is weirdly deformed

The weights are likely not normalized. Check all display meshes and proxies:

1. In Weight Paint mode, use **Weights -> Normalize All**.
2. Export the scene again.
3. Import the display meshes into the `.flver` again.
4. Export the `.hkx` again.

### Vertices are flying into space

- **The weights are not normalized:** do the same as above.
- **Some vertices have no weights:** normalizing doesn't fix these, you have to weight paint them. The **Issues** box in the addon shows if a mesh has any.
- **Wrong vertex order:** your mesh could be edited after you made the `.flver`, so it's different from the one in it. Import the FBX into the `.flver` again, see [Import the meshes](flver.md#import-the-meshes).

### The cloth doesn't move

- Check that the export worked and Havok didn't write an empty `.hkx`.
- Check that the `.dcx` has both the `.hkx` and the `.clm2` in it.
- Check that the mesh has a material with `_cloth` in its name.

### The game crashes

For Dark Souls 3 and Bloodborne, the proxy and the display mesh need more than 1 active vertex group each. Also check that you converted the `.xml` to 2014 first, and that DS3HavokConverter didn't give any warnings.

## Still not working?

Ask on the [?ServerName?](https://discord.gg/emk4E6ny) Discord server. Feel free to ping me there, my name is `Tlarok`.
