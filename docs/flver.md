# Flver

Back to [Blender](index.md)

## Before you start

After the export, the Filter Manager window opened and Blender showed the message `Exported "path to the fbx"`. That's the FBX you're going to use here.

1. Take the `.dcx` of your game from the [premade files](https://github.com/tlarok/souls-cloth-kit/archive/refs/heads/main.zip), or the `.dcx` of the file you're working with.
2. Unpack it with [WitchyBND](https://github.com/ividyon/WitchyBND/releases/tag/3.0.1.0). There will be a `.flver` file inside.

## Open the files

1. Open [FbxImporter](https://github.com/The12thAvenger/FbxImporter/releases/tag/v1.12.0).
2. Press **File -> Import Fbx** and choose the FBX from the path in the Blender message.
3. Press **File -> Open** and choose the `.flver`.

![File menu in FbxImporter](assets/images/fbximporter_file.png){ width="500" }

The meshes of your scene are now in the list on the right, **Fbx Meshes**.

## Import the meshes

**First the meshes with cloth simulation, then all the others.**

!!! warning
    Don't add the proxy and the collidables. Only Havok needs them.

1. In **Fbx Meshes**, select the meshes that are going to have cloth simulation. Hold **Ctrl** to select more than one.
2. Press **Add To Flver**.

    ![Cloth meshes selected in FbxImporter](assets/images/fbximporter_add.png){ width="500" }

3. A new window opens, **Mesh Import Options**. Choose a cloth material from [Materials](#materials), you can type its name at the top to find it.
4. Choose the **Transform**, see [Transform](#transform).
5. Leave the rest as it is and press **Ok**.

    ![Mesh Import Options with a cloth material](assets/images/fbximporter_options.png){ width="330" }

6. Now select the meshes without simulation and do the same, but choose a material that is not for cloth.

## Transform

It has to match the **Transform** you chose in the addon's settings:

| Transform in the addon | Transform in FbxImporter |
|---|---|
| None (raw Havok) | None |
| Mirror X | Mirror X |
| Z-up | Custom, with the values below |
| Z-up + mirror X | Custom, with the values below |

Values for **Custom**:

=== "Z-up"

    ```
     1  0  0
     0  0 -1
     0  1  0
    ```

=== "Z-up + mirror X"

    ```
    -1  0  0
     0  0 -1
     0  1  0
    ```

## Materials

Each game uses different materials.

=== "Elden Ring"

    Before the window opens, you'll see `Unable to determine target game`. Choose **Elden Ring**.

    ![Unable to determine target game](assets/images/fbximporter_game.png){ width="400" }

    | Meshes | Material |
    |---|---|
    | With cloth simulation, with transparency | `c[amsn]_e_cloth.matxml` |
    | Without simulation, with transparency | `c[amsn]_e.matxml` |

=== "Elden Ring Nightreign"

    | Meshes | Material |
    |---|---|
    | With cloth simulation | `p[bd_m_5000]_body_cloth.matxml` |
    | Without simulation | `p[bd_m_5000]_body.matxml` |

    You can also use the same `.flver` as for Elden Ring if you want to use the same materials, the game supports it.

=== "Dark Souls 3 and Bloodborne"

    | Meshes | Material |
    |---|---|
    | With cloth simulation | `p[arsn]_cloth.mtd` |
    | Without simulation, with transparency | `p[arsn]_e.mtd` |

    If you want transparency on the cloth, rename its material later in [FLVER Editor](https://github.com/Pear0533/FLVER_Editor/releases/tag/release-2.5) and add `_e` before `_cloth`, so it becomes `p[arsn]_e_cloth.mtd`.

## Save

Once you've imported everything you want to see in the game, press **Ctrl + S** or **File -> Save**.

Keep this `.flver` for later. You will use it to validate your cloth sim during the Havok export.

Next: [Havok](havok.md)
