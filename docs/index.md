# Havok FBX Importer

A Blender addon for making Havok cloth simulations. It needs Havok Content Tools and is based on [fbximporter](https://github.com/andrelo1/fbximporter), a scene converter built on the Havok 2014 SDK. The addon was designed for cloth, but it supports animations as well.

## Before you start

This guide is for users who already know the basics of Blender and Souls modding.

- **New to 3D modeling?** Start with a few Blender guides first.
- **New to Souls modding?** Join the [?ServerName?](https://discord.gg/emk4E6ny) Discord server.

Once you can import a model into a supported game without issues, you're ready for this guide.

## Supported games

- Elden Ring
- Elden Ring Nightreign
- Dark Souls 3
- Bloodborne

### Possible games

These are not covered by the guide. They would need tools that likely don't exist yet.

- Dark Souls 2 (original and SOTFS)
- Sekiro

## Downloads

### Required

- [Blender](https://www.blender.org/download/) 3.2 or newer
- [Visual C++ Redistributable for Visual Studio 2012](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170#visual-studio-2012-vc-110)
- [Havok FBX Importer](https://github.com/tlarok/blender-fbximporter/releases/tag/v4.00), the addon itself
- [Resources](https://drive.google.com/file/d/190iheSf0UHfU0XdSG0hd7ueUEtLxtpyP/view), with the Havok installer and the new DLL

### Used during the guide

- [WitchyBND](https://github.com/ividyon/WitchyBND/releases/tag/3.0.1.0)
- [FbxImporter](https://github.com/The12thAvenger/FbxImporter/releases/tag/v1.12.0)
- [FLVER Editor](https://github.com/Pear0533/FLVER_Editor/releases/tag/release-2.5)
- [Premade files for this guide](https://github.com/tlarok/souls-cloth-kit/archive/refs/heads/main.zip)

### You might also need

- [DS3HavokConverter](https://github.com/The12thAvenger/DS3HavokConverter/releases/tag/v1.1)
- [hkxpackbb](https://discord.com/channels/529802828278005773/529900741998149643/699509305929629849)
- [hkxpack](https://discord.com/channels/529802828278005773/529900741998149643/1187076379116839033)
- [Aqua Toolset](https://github.com/Shadowth117/Aqua-Toolset/releases/tag/12_21_2026)

!!! note
    The hkxpack and hkxpackbb links only work after you join the [?ServerName?](https://discord.gg/emk4E6ny) Discord server.

## Getting ready

### Install Havok

1. Download the zip from [Resources](https://drive.google.com/file/d/190iheSf0UHfU0XdSG0hd7ueUEtLxtpyP/view) and unzip it anywhere.
2. In the unzipped Resources, open `keycodes.txt` and copy the text.
3. Run `HavokContentTools_2018-1-0_20181113_64Bit.exe`.
4. In **Product Selection**, paste the copied text into the text field.
5. In **Choose Components**, you can turn off **Software Plugins** if you're not going to use 3ds Max.
6. Copy the installation path and save it somewhere. You will need it in the next steps.
7. In the unzipped Resources, open `\New DLL` and copy the `.dll` file.
8. Go to the installation path, open `HavokContentTools\filters` and paste the `.dll` there. Overwrite the old file.
9. In `\HavokContentTools`, find `hctStandAloneFilterManager.exe` and copy its location. You will need it for the addon.

### Install the addon

**Blender 4.2 or newer:** drag the zip into the Blender window and confirm.

**Older versions:**

1. At the top left, open **Edit -> Preferences**.
2. Open **Add-ons** on the left.
3. Click **Install** at the top right and choose the downloaded zip.

### Set up the addon

1. Open **Edit -> Preferences -> Add-ons** and find **Havok FBX Importer**.
2. Make sure its checkbox is on, then open its details.
3. At **Filter Manager**, click the folder icon, go to the location you saved and choose `hctStandAloneFilterManager.exe`.
4. At **Transform**, choose the transform you're going to work with.

![Addon settings](assets/images/addon_settings.png)

## General info

### Panels

Press **N** in the 3D view to show the sidebar, then open the **Havok Cloth** tab. The addon only shows the options for the type of object you have selected.

=== "Armature"

    ![Sidebar with an armature selected](assets/images/buttons_skeleton.png){ width="300" }

=== "Mesh"

    ![Sidebar with a mesh selected](assets/images/buttons_mesh.png){ width="300" }

=== "Collidable"

    ![Sidebar with a collidable selected](assets/images/buttons_collidable.png){ width="300" }

### Collidables

Collidables are shapes that help keep the cloth off the body. The addon supports 6 types, but you will likely need 3 at most.

- Sphere
- Capsule
- Plane
- Convex Geometry
- Convex Heightfield
- Tapered Capsule

![All 6 collidable types](assets/images/collidables.png){ width="650" }

### Selection attributes

When you set up the cloth, Havok asks for a **simulation** selection and a **fixed** selection. For the simulation you can choose `ALL`, but you always have to make the fixed selection yourself.

The addon can save vertices or faces, depending on your select mode. This guide only needs vertices.

### Float attributes

These are in the **Floats** section of the panel. Havok has 3 types, and you choose one in **Data Type**:

- Float
- Distance
- Angle

Constraints use these attributes. For example, a **Distance** attribute can limit how far the cloth is allowed to move. You could use one value for the whole mesh, but an attribute gives you much more control, because every vertex has its own value.

## Addon

### Prepare the armature and mesh

The [premade files](https://github.com/tlarok/souls-cloth-kit/archive/refs/heads/main.zip) have FBX files of the player for each game, with the armature and the correct names already in them. Each game has 4 of them, choose the one that matches **Transform** in the addon's settings and import it into Blender:

| Transform | File |
|---|---|
| None (raw Havok) | `none.fbx` |
| Mirror X | `mirror_x.fbx` |
| Z-up | `z_up.fbx` |
| Z-up + mirror X | `z_up_mirror_x.fbx` |

!!! warning
    Don't rotate or mirror the armature by hand, it breaks the bone rotation in Havok. If you want another orientation, use another file and change **Transform** to match.

!!! note
    If you're using the `Better FBX` addon, import the premade FBX without it. The bone tails in this armature are placed specifically for cloth sim, and Better FBX changes them into a direction that is more convenient to view. You can still use it for meshes afterwards, as long as the armature was imported without it.

    If you don't like the trailing bone tails, press **Sphere Bones** in the **Cloth Collidables** panel to turn them into transparent spheres.

1. Rig your model to the armature.
2. Normalize the weights. In Weight Paint mode use **Weights -> Normalize All**, or turn on the **Validate** checkbox next to **Export** in the addon's panel.
3. Make the mesh triangular, or turn on the same **Validate**, so the mesh matches the one you later import into the `.flver`.
4. When the model is finished, select the meshes and the armature and use **Object -> Apply -> All Transforms**.

??? example "Where to find Normalize All and Auto Normalize"
    **Normalize All** in Weight Paint mode:

    ![Normalize All](assets/images/normilize_all.png){ width="600" }

    **Auto Normalize**, which keeps the weights normalized while you paint:

    ![Auto Normalize](assets/images/auto_normilize.png){ width="280" }

!!! note
    The addon helps with this. The **Issues** box in the panel lists what could cause trouble later for the selected mesh, and **Validate** triangulates the mesh and normalizes the weights for you during export.

Using a model that is not in the premade files? Convert its `.flver` to FBX with [SoulsModelTool](https://github.com/Shadowth117/Aqua-Toolset/releases/tag/12_21_2026) from Aqua Toolset.

The armature you get from the `.flver` has to be renamed to the name of its animation skeleton. If you use the premade FBX, keep its name as it is.

To find the name of the skeleton:

1. Unpack the `.anibnd.dcx` of the character. For the player it's usually `\Game\chr\c0000.anibnd.dcx`. Other characters have their own `cXXXX.anibnd.dcx`, with the same number as their model `.dcx`.
2. Open the `skeleton.hkx` from it with `PreviewTool.exe` from your Havok folder.

### Choose the type of simulation

The topology of a high poly mesh doesn't always fit Havok, so it can deform badly. In that case add a second, simpler mesh: the **proxy**. Havok simulates the proxy, and the proxy deforms the **display mesh**, which is the mesh you want to see in game.

The proxy should be a seamless mesh with even topology that wraps around the display mesh. It should also have the same weight paint, which you can transfer from the display mesh onto the proxy. See the example below, the proxy is on the left and the display mesh on the right.

![Proxy next to the display mesh](assets/images/proxy_display.png){ width="450" }

### Create selections

Selections tell Havok which vertices to use for what. You will need at least the fixed one, those vertices stay attached to the body and hold the rest of the cloth. Without it the cloth has nothing to hold on to and falls off.

!!! note
    Save your `.blend` file first. The addon stores its data in the `export_data` folder next to it, or in **Export folder** if you set one.

1. Select the mesh you're going to simulate. If you use a proxy, that's the proxy.
2. Go to Edit Mode and use vertex select mode.
3. Select the vertices that should not be simulated, for example the top row of a cape or the waist of a skirt.
4. In **Name**, type `fixed` or any other name you will recognize in Havok.
5. Press **Save selection**.

![Fixed selection on a skirt](assets/images/selection_fixed.png){ width="650" }

If you don't want to simulate the whole mesh, do the same for the vertices you do want and name it `simulated`, for example. The fixed vertices should be part of it too. Otherwise you can choose `ALL` in Havok later.

You can save the same selection on multiple meshes at once, just have all of them selected.

To change a selection later, use **Manage**:

- **Select selection** selects the vertices of the one chosen in **Selection**. Change what you need and press **Save selection** again with the same name.
- **Rename selection** gives it a new name.
- **Deletes selection** removes it.

### Create float attributes

You only need these if one value for the whole mesh is not enough. The most common one is distance: the cloth should barely move near the fixed vertices and move more the further it is from them.

1. In Weight Paint mode, paint a new vertex group. Don't use one that belongs to a bone.
2. In **Type**, choose **Vertex group**, then choose the group you painted below.
3. In **Data Type**, choose what it's for, **Distance** in this case.
4. Set **Min** and **Max**. The addon normalizes the export to values between those two.
5. Press **Save float group**.

![Distance group on a skirt](assets/images/float_distance.png){ width="650" }

For example, with Min `0` and Max `0.2`:

| Weight | Distance it can move |
|---|---|
| 0 (blue) | 0 |
| 0.5 (green) | 0.1 |
| 1 (red) | 0.2 |

!!! note
    Choose the group before you set **Min** and **Max**. Choosing a group loads its saved values, or 0 and 1 if it wasn't saved yet.

You can also use a color attribute instead of a vertex group, choose **Color** in **Type** for that. Black is Min and white is Max.

If you paint the group again later, you don't have to save it again. You only need to do that when you change **Min**, **Max**, **Data Type** or **Name**.

### Add collidables

Collidables give you slightly more control over where the cloth is supposed to go. They're not a perfect wall: the cloth will often clip if the mesh has bad weight paint, or if the allowed distance lets it move all the way through the collidable.

**To place one on the armature:**

1. Select the armature and go to Pose Mode.
2. Select one bone for a sphere, or two bones for a capsule between them.
3. Press **Place collidable**.

On the left are two selected bones, on the right is the capsule you get from them:

![Placing a capsule between two bones](assets/images/place_capsule.png){ width="600" }

!!! note
    Havok guesses the bone from the collidable's name, and it's usually right. If it's not, you can set the bone yourself in the [Havok step](havok.md#collision). Remember which bone each collidable should follow, because **Bone** is only visible in Blender.

**To change its size:**

- **Capsule:** set **Length** and press **Apply length**. For the thickness, set **Top** and **Bottom** and press **Apply radius**. If those two are different, it becomes a tapered capsule.
- **Sphere:** scale it in Blender like any other object.

You can move and rotate them freely. When you're done, press **Save** under **Manage**, it saves all collidables in the scene.

- **Recover** brings all spheres and capsules back to how they were saved, so anything you didn't save is lost.
- **Delete** removes the one chosen in **Saved** from the list. The object stays in the scene as a normal mesh.

**To use your own mesh:**

1. Select the mesh and choose what it should be in **Type**.
2. Press **Set type**.
3. Choose the bone it should follow in **Bone**. This is only visible in Blender, you can set it in the [Havok step](havok.md#collision) if Havok guesses wrong.

If you choose **Sphere**, **Plane** or **Capsule**, Havok just fits that shape around your mesh, and it works fine.

!!! warning
    Using your own mesh as a convex shape is not recommended. Collidables are static, so it will be stuck to the motion of one bone. Convex shapes are also not optimized for this, and any cloth lying on one will likely start flickering.

### Create HKO

The Filter Manager needs specific settings to process your scene: which filters to use, in what order, and how to transform the scene back to what the game uses. **Create HKO** makes a file with those settings, so you don't have to set them up by hand.

1. Make sure your `.blend` file is saved.
2. In the addon's settings, check that **Transform** matches the premade FBX you imported.
3. Press **Create HKO**.

It creates `defaults.hko` in `export_data\bin`, and the Filter Manager loads it by itself every time you open your scene from the addon.

You only need to do this once per project. Press it again if you change **Transform** or **Export folder**.

!!! warning
    It replaces the old `defaults.hko`. If you saved your own settings into that file, they will be lost.

### Export

![Export section of the panel](assets/images/buttons_export.png){ width="350" }

1. Select each of your cloth meshes and check the **Issues** box. If there is no box, the mesh is fine.
2. Turn on **Validate** if the meshes are not triangulated or normalized yet.
3. Press **Export**.

The addon exports the whole scene and opens it in the Filter Manager. If you closed it and want to open the same scene again, press **Open Scene**, you don't have to export again.

!!! warning
    **Validate** changes the meshes in your scene, not just the exported ones. Use these same meshes when you import them into the `.flver` later, otherwise they won't match.

??? info "What the issues mean"
    | Issue | What to do |
    |---|---|
    | mesh is not triangular | Triangulate it or turn on **Validate** |
    | no UV map | Add a UV map |
    | materials, must be 1 or none | Leave one material on the mesh, or separate it by material |
    | edges so short that vertices could be merged | Merge those vertices or move them apart |
    | vertices without a face | Remove them: in Edit Mode, press **A** to select everything, press **F3**, type `delete loose` and choose **Delete Loose** |
    | vertices without weights | Weight paint them, otherwise they won't follow the body |

**To export only a part of the scene,** use collections:

- `white_list`: only the objects in this collection will be exported.
- `black_list`: everything except the objects in this collection will be exported.

If you have both, only `white_list` is used. The armature of an exported mesh is always included.

**Check the Filter Manager.** The list in the middle should have these filters in this order:

1. Transform Scene
2. Create Tangents
3. Create Skeletons
4. Create Cloth Collidables
5. Setup Cloth
6. Execute Cloth Setup (DS3)
7. Prune Types
8. Write to Platform

![Filter Manager after an export](assets/images/filter_manager.png){ width="650" }

If the list is empty, close it, press **Create HKO** and then **Open Scene**.

Next: [Flver](flver.md)
