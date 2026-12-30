# Havok

Back to [Flver](flver.md)

Your scene is open in the Filter Manager. If you closed it, press **Open Scene** in Blender.

## Filter Manager

As said on the Blender page, you should see the Filter Manager with these filters:

1. Transform Scene
2. Create Tangents
3. Create Skeletons
4. Create Cloth Collidables
5. Setup Cloth
6. Execute Cloth Setup (DS3)
7. Prune Types
8. Write to Platform

![Filter Manager after an export](assets/images/filter_manager.png){ width="650" }

??? warning "My list looks different"
    - **The list is empty:** close the Filter Manager, press **Create HKO** in Blender and then **Open Scene**.
    - **Some filters are missing:** Havok might not be installed correctly. Go back to [Install Havok](index.md#install-havok) and reinstall it with the correct keys.
    - **`Execute Cloth Setup (DS3)` is different from the image:** you missed the `.dll` step. Go back to [Install Havok](index.md#install-havok) and replace the `.dll`.

If everything is there, open the Cloth Setup Tool:

1. In the list, select **Setup Cloth**.
2. On the right you'll see **Cloth Setup Tool Mode**. Select **Standalone** if it's not selected.
3. Press **Launch Cloth Setup Tool**. It should open a new window.

![Setup Cloth in the Filter Manager](assets/images/hv_setup_cloth.png){ width="600" }

## Cloth Setup

In the new window you'll see an empty cloth setup called `Cloth`. Delete it.

![Empty cloth in the Cloth Setup Tool](assets/images/hv_empty_cloth.png){ width="420" }

Now follow one of these 3 types of cloth simulation:

| Type | What it does | Use it for |
|---|---|---|
| [Simple (1 mesh)](#simple-1-mesh) | The mesh is simulated directly | Low poly meshes |
| [Thick (1 mesh)](#thick-1-mesh) | One part of the mesh is simulated and deforms another part of the same mesh | Meshes with thickness |
| [Thick (2 meshes)](#thick-2-meshes) | The proxy is simulated and deforms the display mesh | High poly meshes |

## Simple (1 mesh)

The mesh is simulated directly. You need the fixed selection on this mesh.

### Create the cloth

1. At the top left, open **Script** and choose **Wizard Browser...**.

    ![Script menu](assets/images/wizard_browser_menu.png){ width="320" }

2. In the new window, choose **Character Simple Clothing**.

    ![Wizard Browser](assets/images/wizard_browser.png){ width="550" }

3. Another window opens with the settings:

    ![Character Simple Clothing Wizard](assets/images/wizard_simple.png){ width="550" }

    | Setting | What to choose |
    |---|---|
    | Mesh | The mesh you want to have cloth simulation |
    | Skeleton | The armature from your Blender scene |
    | Simulated Verts | The vertices you want to simulate, either your selection or `<ALL>` |
    | Fixed Particles | Your fixed selection. You have to create one, Havok needs at least one fixed vertex |
    | Max Distance | Your float attribute with the type **Distance**, or one value for the whole mesh |
    | Add Stretch Links | Keep it on |

4. Press **OK**.

You will see the new cloth in the **Cloth Items** list on the left.

### Set it up

These are the recommended settings.

Everything here is inside your new cloth. Click the `+` next to a name to open it.

#### States

1. Select **States**, then the state inside, and rename it to `#01#`.
2. Go back to **States** and press the file icon. It creates a new state, rename it to `#00#`.

![Name of a state](assets/images/hv_state.png){ width="650" }

#### Transform set

1. Select **Transform Sets**, then the one inside. Its name is your armature's name with `TransformSet` or `Transforms` after it.
2. Remove that last word and the space before it, so only the armature's name is left. For example, `Master TransformSet` becomes `Master`.

![Name of the transform set](assets/images/hv_transform_set.png){ width="650" }

#### Skin operator

1. Select **Operators**, then the one called your mesh's name + `SkinOp`.
2. Turn off **Tangents** and **Bitangents**.

![Tangents and Bitangents in the skin operator](assets/images/hv_skin.png){ width="650" }

#### Gravity and damping

1. Select **Sim Cloths**, then the one inside.
2. Set **Gravity** to `0`, `-9.81`, `0` if it shows something else.
3. Set **Damping / second** to `0.9`.

![Gravity and damping](assets/images/hv_sim_cloth.png){ width="650" }

#### Mass and constraints

1. Inside the same sim cloth, select **Constraints Options**.
2. Set **Mass** to `0.33`.

    ![Mass and the list of constraints](assets/images/hv_constraints.png){ width="650" }

3. In the **Constraints** list you should see 3 of them, with the types **Standard Link**, **Stretch Link** and **Local Range**.
4. Press the file icon on the right to create 2 more: **Bend Stiffness Constraints** and **Transition Constraints**.

    ![Create New Constraint window](assets/images/hv_new_constraint.png){ width="550" }

5. Select the new `BendStiffness Constraint` to open its settings. Set **Bend Stiffness** to `0.1`, or choose your float attribute with the type **Float**.

    ![Bend Stiffness settings](assets/images/hv_bend_stiffness.png){ width="650" }

!!! note
    Havok has a bug: you can't edit the first 3 constraints until you restart the tool. If you want to edit them, press **Ctrl + S**, close the window and open it again from the Filter Manager.

#### Collision

Only if you created collidables. Remember that a collidable is a static object that follows a single bone, so you can't make one collidable for the whole body.

1. Inside the same sim cloth, select **Collision Options**.
2. Set **Radius** to `0.02`, or choose your float attribute with the type **Distance**.
3. If **Collidables** is empty, press the file icon on the right to add the ones you created.

    ![Collision Options with collidables](assets/images/hv_collision.png){ width="450" }

4. A new window opens. Select the collidables you need, hold **Ctrl** to select more than one.
5. Leave **Collide With Particles** on `<ALL>`. If only some vertices should collide, choose a selection you made for them.
6. If you have many collidables that could overlap, you can turn on **Enable Pinch Detection**. Hover over it to see its description.
7. Press **Add** once you're done.

**If a collidable follows the wrong bone:** Havok takes the bone from the collidable's name. Double click the collidable and choose the right bone in **Associated Bone**.

![Associated Bone of a collidable](assets/images/hv_collidable_bone.png){ width="450" }

#### Total mass

1. Inside the same sim cloth, open **Advanced Options** and select **Particle-Force Interaction**.
2. Turn on **Set Total Mass** and set it to `10`.

![Total mass](assets/images/hv_total_mass.png){ width="650" }

#### Simulate

This one is optional.

1. Go to **Operators**, select **Simulate**, then **Default Config** inside it.
2. Select **Smart Iterate** and press **Tweak Smart Order**. It applies the execution order for you, so you don't have to change anything else here.

![Smart Iterate in the Default Config](assets/images/hv_simulate.png){ width="650" }

#### Skin transition

Only for Elden Ring and Elden Ring Nightreign.

1. Press **Ctrl + S**, just in case.
2. Open **Script -> Wizard Browser...** again and choose **Create Skin Transitions**.
3. In **Cloth**, choose your current cloth.
4. In **Simulated State**, choose `#01#`.
5. Press **Create Skin Transitions**.

    ![Skin Transitions Wizard](assets/images/hv_transition_wizard.png){ width="450" }

6. Select **Operators**, then `Skin Sim`. If **Tangents** and **Bitangents** are on, turn them off.

#### Save

Press **Ctrl + S** to save.

You can repeat these steps for as many meshes as you have with a `_cloth` material in your `.flver`. Once they're all done and saved, you can close the window.

Next: [Export](#export)

Want to know what each value means? See [Explanation](#explanation).

## Thick (1 mesh)

One part of the mesh is simulated, and it deforms another part of the same mesh. You need 3 selections on this mesh: one to simulate, one to deform and the fixed one.

### Create the cloth

1. At the top left, open **Script** and choose **Wizard Browser...**.

    ![Script menu](assets/images/wizard_browser_menu.png){ width="320" }

2. In the new window, choose **Character Thick Clothing (Single Mesh)**.

    ![Wizard Browser](assets/images/wizard_browser.png){ width="550" }

3. Another window opens with the settings:

    ![Character Thick Clothing (Single Mesh) Wizard](assets/images/wizard_thick_one_mesh.png){ width="600" }

    | Setting | What to choose |
    |---|---|
    | Mesh | The mesh you want to have cloth simulation |
    | Skeleton | The armature from your Blender scene |
    | Simulated Verts | The selection you want to simulate |
    | Deformed Verts | The selection that should follow the simulated one |
    | Fixed Particles | Your fixed selection. You have to create one, Havok needs at least one fixed vertex |
    | Max Dist | Your float attribute with the type **Distance**, or one value for the whole mesh |
    | Add Stretch Links | Keep it on |

4. Press **OK**.

You will see the new cloth in the **Cloth Items** list on the left.

### Set it up

These are the recommended settings.

Everything here is inside your new cloth. Click the `+` next to a name to open it.

#### States

1. Select **States**, then the state inside, and rename it to `#01#`.
2. Go back to **States** and press the file icon. It creates a new state, rename it to `#00#`.

![Name of a state](assets/images/hv_state.png){ width="650" }

#### Transform set

1. Select **Transform Sets**, then the one inside. Its name is your armature's name with `TransformSet` or `Transforms` after it.
2. Remove that last word and the space before it, so only the armature's name is left. For example, `Master TransformSet` becomes `Master`.

![Name of the transform set](assets/images/hv_transform_set.png){ width="650" }

#### Skin operator

1. Select **Operators**, then `Skin`.
2. Turn off **Tangents** and **Bitangents**.
3. Select `Deform Rest Of Mesh` and turn them off there too.

![Tangents and Bitangents in the skin operator](assets/images/hv_skin.png){ width="650" }

#### Gravity and damping

1. Select **Sim Cloths**, then the one inside.
2. Set **Gravity** to `0`, `-9.81`, `0` if it shows something else.
3. Set **Damping / second** to `0.9`.

![Gravity and damping](assets/images/hv_sim_cloth.png){ width="650" }

#### Mass and constraints

1. Inside the same sim cloth, select **Constraints Options**.
2. Set **Mass** to `0.33`.

    ![Mass and the list of constraints](assets/images/hv_constraints.png){ width="650" }

3. In the **Constraints** list you should see 3 of them, with the types **Standard Link**, **Stretch Link** and **Local Range**.
4. Press the file icon on the right to create 2 more: **Bend Stiffness Constraints** and **Transition Constraints**.

    ![Create New Constraint window](assets/images/hv_new_constraint.png){ width="550" }

5. Select the new `BendStiffness Constraint` to open its settings. Set **Bend Stiffness** to `0.1`, or choose your float attribute with the type **Float**.

    ![Bend Stiffness settings](assets/images/hv_bend_stiffness.png){ width="650" }

!!! note
    Havok has a bug: you can't edit the first 3 constraints until you restart the tool. If you want to edit them, press **Ctrl + S**, close the window and open it again from the Filter Manager.

#### Collision

Only if you created collidables. Remember that a collidable is a static object that follows a single bone, so you can't make one collidable for the whole body.

1. Inside the same sim cloth, select **Collision Options**.
2. Set **Radius** to `0.02`, or choose your float attribute with the type **Distance**.
3. If **Collidables** is empty, press the file icon on the right to add the ones you created.

    ![Collision Options with collidables](assets/images/hv_collision.png){ width="450" }

4. A new window opens. Select the collidables you need, hold **Ctrl** to select more than one.
5. Leave **Collide With Particles** on `<ALL>`. If only some vertices should collide, choose a selection you made for them.
6. If you have many collidables that could overlap, you can turn on **Enable Pinch Detection**. Hover over it to see its description.
7. Press **Add** once you're done.

**If a collidable follows the wrong bone:** Havok takes the bone from the collidable's name. Double click the collidable and choose the right bone in **Associated Bone**.

![Associated Bone of a collidable](assets/images/hv_collidable_bone.png){ width="450" }

#### Total mass

1. Inside the same sim cloth, open **Advanced Options** and select **Particle-Force Interaction**.
2. Turn on **Set Total Mass** and set it to `10`.

![Total mass](assets/images/hv_total_mass.png){ width="650" }

#### Simulate

This one is optional.

1. Go to **Operators**, select **Sim**, then **Default Config** inside it.
2. Select **Smart Iterate** and press **Tweak Smart Order**. It applies the execution order for you, so you don't have to change anything else here.

![Smart Iterate in the Default Config](assets/images/hv_simulate.png){ width="650" }

#### Skin transition

Only for Elden Ring and Elden Ring Nightreign.

1. Press **Ctrl + S**, just in case.
2. Open **Script -> Wizard Browser...** again and choose **Create Skin Transitions**.
3. In **Cloth**, choose your current cloth.
4. In **Simulated State**, choose `#01#`.
5. Press **Create Skin Transitions**.

    ![Skin Transitions Wizard](assets/images/hv_transition_wizard.png){ width="450" }

6. Select **Operators**, then the new skin operator, `[Skin]` in the screenshot. Turn off **Tangents** and **Bitangents**.

    ![New skin operator](assets/images/hv_transition_skin.png){ width="650" }

#### Save

Press **Ctrl + S** to save.

You can repeat these steps for as many meshes as you have with a `_cloth` material in your `.flver`. Once they're all done and saved, you can close the window.

Next: [Export](#export)

Want to know what each value means? See [Explanation](#explanation).

## Thick (2 meshes)

The proxy is simulated, and it deforms the display mesh. You need the fixed selection on the proxy.

### Create the cloth

1. At the top left, open **Script** and choose **Wizard Browser...**.

    ![Script menu](assets/images/wizard_browser_menu.png){ width="320" }

2. In the new window, choose **Character Thick Clothing (Two Meshes)**.

    ![Wizard Browser](assets/images/wizard_browser.png){ width="550" }

3. Another window opens with the settings:

    ![Character Thick Clothing (Two Meshes) Wizard](assets/images/wizard_thick_two_mesh.png){ width="600" }

    | Setting | What to choose |
    |---|---|
    | Display Mesh | The mesh you want to see in game |
    | Deformed Verts | The vertices of the display mesh that should follow the proxy, either your selection or `<ALL>` |
    | Simulation Mesh | The proxy |
    | Skeleton | The armature from your Blender scene |
    | Fixed Particles | Your fixed selection on the proxy. You have to create one, Havok needs at least one fixed vertex |
    | Max Distance | Your float attribute with the type **Distance** on the proxy, or one value for the whole proxy |
    | Add Stretch Links | Keep it on |

4. Press **OK**.

You will see the new cloth in the **Cloth Items** list on the left.

![States and operators with two meshes](assets/images/hv_thick_two_operators.png){ width="420" }

### Set it up

These are the recommended settings.

Everything here is inside your new cloth. Click the `+` next to a name to open it.

#### States

1. Select **States**, then the state inside, and rename it to `#01#`.
2. Go back to **States** and press the file icon. It creates a new state, rename it to `#00#`.

![Name of a state](assets/images/hv_state.png){ width="650" }

#### Transform set

1. Select **Transform Sets**, then the one inside. Its name is your armature's name with `TransformSet` or `Transforms` after it.
2. Remove that last word and the space before it, so only the armature's name is left. For example, `Master TransformSet` becomes `Master`.

![Name of the transform set](assets/images/hv_transform_set.png){ width="650" }

#### Skin operator

1. Select **Operators**, then `Skin Display`.
2. Turn off **Tangents** and **Bitangents**.
3. Select `Deform Display Mesh` and turn them off there too.

![Tangents and Bitangents in the skin operator](assets/images/hv_skin.png){ width="650" }

#### Gravity and damping

1. Select **Sim Cloths**, then the one inside.
2. Set **Gravity** to `0`, `-9.81`, `0` if it shows something else.
3. Set **Damping / second** to `0.9`.

![Gravity and damping](assets/images/hv_sim_cloth.png){ width="650" }

#### Mass and constraints

1. Inside the same sim cloth, select **Constraints Options**.
2. Set **Mass** to `0.33`.

    ![Mass and the list of constraints](assets/images/hv_constraints.png){ width="650" }

3. In the **Constraints** list you should see 3 of them, with the types **Standard Link**, **Stretch Link** and **Local Range**.
4. Press the file icon on the right to create 2 more: **Bend Stiffness Constraints** and **Transition Constraints**.

    ![Create New Constraint window](assets/images/hv_new_constraint.png){ width="550" }

5. Select the new `BendStiffness Constraint` to open its settings. Set **Bend Stiffness** to `0.1`, or choose your float attribute with the type **Float**.

    ![Bend Stiffness settings](assets/images/hv_bend_stiffness.png){ width="650" }

!!! note
    Havok has a bug: you can't edit the first 3 constraints until you restart the tool. If you want to edit them, press **Ctrl + S**, close the window and open it again from the Filter Manager.

#### Collision

Only if you created collidables. Remember that a collidable is a static object that follows a single bone, so you can't make one collidable for the whole body.

1. Inside the same sim cloth, select **Collision Options**.
2. Set **Radius** to `0.02`, or choose your float attribute with the type **Distance**.
3. If **Collidables** is empty, press the file icon on the right to add the ones you created.

    ![Collision Options with collidables](assets/images/hv_collision.png){ width="450" }

4. A new window opens. Select the collidables you need, hold **Ctrl** to select more than one.
5. Leave **Collide With Particles** on `<ALL>`. If only some vertices should collide, choose a selection you made for them.
6. If you have many collidables that could overlap, you can turn on **Enable Pinch Detection**. Hover over it to see its description.
7. Press **Add** once you're done.

**If a collidable follows the wrong bone:** Havok takes the bone from the collidable's name. Double click the collidable and choose the right bone in **Associated Bone**.

![Associated Bone of a collidable](assets/images/hv_collidable_bone.png){ width="450" }

#### Total mass

1. Inside the same sim cloth, open **Advanced Options** and select **Particle-Force Interaction**.
2. Turn on **Set Total Mass** and set it to `10`.

![Total mass](assets/images/hv_total_mass.png){ width="650" }

#### Simulate

This one is optional.

1. Go to **Operators**, select **Simulate**, then **Default Config** inside it.
2. Select **Smart Iterate** and press **Tweak Smart Order**. It applies the execution order for you, so you don't have to change anything else here.

![Smart Iterate in the Default Config](assets/images/hv_simulate.png){ width="650" }

#### Skin transition

Only for Elden Ring and Elden Ring Nightreign.

1. Press **Ctrl + S**, just in case.
2. Open **Script -> Wizard Browser...** again and choose **Create Skin Transitions**.
3. In **Cloth**, choose your current cloth.
4. In **Simulated State**, choose `#01#`.
5. Press **Create Skin Transitions**.

    ![Skin Transitions Wizard](assets/images/hv_transition_wizard.png){ width="450" }

6. Select **Operators**, then the new skin operator, `[Skin]` in the screenshot. Turn off **Tangents** and **Bitangents**.

    ![New skin operator](assets/images/hv_transition_skin.png){ width="650" }

#### Save

Press **Ctrl + S** to save.

You can repeat these steps for as many meshes as you have with a `_cloth` material in your `.flver`. Once they're all done and saved, you can close the window.

Next: [Export](#export)

Want to know what each value means? See [Explanation](#explanation).

## Explanation

This is the same for all 3 types.

### Values

| Value | What it means |
|---|---|
| Gravity | The direction and strength of the force that pulls the cloth |
| Damping / second | How long the mesh takes to get to its rest pose, from `0.000001` to `1`. The higher the value, the slower the vertices move |
| Mass | How strongly the constraints affect the simulation. It's the only float attribute that can be higher than `1` |
| Total Mass | Used for wind. The lower the value, the stronger the wind pushes the cloth |

### Constraints

**StandardLinks** tell Havok how far the vertices are allowed to be from each other.

- **Stiffness:** how strong the effect is.
- **Allowed Compression:** how close the vertices are allowed to get to each other.
- **Allowed Stretching:** how far away the vertices are allowed to get from each other.

**StretchLinks** create tension between the simulated and the fixed particles. The fixed particles work like anchors that keep the shape of the mesh.

- **Stiffness:** how strong the effect is.
- **Rigid Factor:** how strongly the anchors keep the shape.

**LocalRange** limits the simulation to a set distance. When you select it, you'll see the limit of each vertex in the preview.

- **Shape:** the shape used to limit the movement.
- **Shape type + Radius:** the general radius.
- **Max Normal Distance:** the maximum distance in the direction of the vertex normal.
- **Min Normal Distance:** the same, but in the opposite direction. It uses negative values, so if you use an attribute, don't forget to turn on **Override Scale** and set **Max** to `-1`.

**Bend Stiffness Constraints** make the cloth stiffer where its faces fold close to each other. Havok doesn't support self collision, so this constraint is used instead.

- **Bend Stiffness:** how strong the effect is.

**Transition Constraints** give the simulation momentum. Hover over each setting to read its description.

### Order of constraints (Simulate)

The order in which the constraints are applied to the simulation. A constraint can be applied twice, or not at all.

- **Sub Steps:** how many times per frame this is done.

## Export

You closed the Cloth Setup Tool and you're back in the Filter Manager. Choose your game:

=== "Elden Ring and Nightreign"

    1. In the Filter Manager, select **Execute Cloth Setup (DS3)**.
    2. Type anything in **Flver Filename**, otherwise you can't press the **...** button. Then press **...** and choose the `.flver` you made in the [Flver step](flver.md).
    3. Select **Write to Platform**.
    4. Press **...** and choose where to save the `.hkx`. It has to be the folder your FBX is in, `export_data\bin` or your own **Export folder**. Havok can't write the file outside of the project location.
    5. In **Format**, choose **Targeted binary**, then `MSVC x64, XBoxOne, Switch64`.
    6. Press **Run Configuration**.

    ![Write to Platform](assets/images/hv_write_to_platform.png){ width="300" }

=== "Dark Souls 3"

    !!! warning
        Make sure that the proxy and the display mesh have more than 1 active vertex group each, otherwise the game will crash.

    1. In the Filter Manager, select **Execute Cloth Setup (DS3)**.
    2. Type anything in **Flver Filename**, otherwise you can't press the **...** button. Then press **...** and choose the `.flver` you made in the [Flver step](flver.md).
    3. Select **Write to Platform**.
    4. Press **...** and choose where to save the `.xml`. It has to be the folder your FBX is in, `export_data\bin` or your own **Export folder**. Havok can't write the file outside of the project location.
    5. In **Format**, choose **XML**.
    6. Press **Run Configuration**.
    7. Convert the `.xml` to a 2014 `.xml` with [DS3HavokConverter](https://github.com/The12thAvenger/DS3HavokConverter/releases/tag/v1.1). The console should not give you any warnings.
    8. Convert the new `.xml` to `.hkx` with [hkxpack](https://discord.com/channels/529802828278005773/529900741998149643/1187076379116839033).

=== "Bloodborne"

    !!! warning
        Make sure that the proxy and the display mesh have more than 1 active vertex group each, otherwise the game will crash.

    1. In the Filter Manager, select **Execute Cloth Setup (DS3)**.
    2. Type anything in **Flver Filename**, otherwise you can't press the **...** button. Then press **...** and choose the `.flver` you made in the [Flver step](flver.md).
    3. Select **Write to Platform**.
    4. Press **...** and choose where to save the `.xml`. It has to be the folder your FBX is in, `export_data\bin` or your own **Export folder**. Havok can't write the file outside of the project location.
    5. In **Format**, choose **XML**.
    6. Press **Run Configuration**.
    7. Convert the `.xml` to a 2014 `.xml` with [DS3HavokConverter](https://github.com/The12thAvenger/DS3HavokConverter/releases/tag/v1.1). The console should not give you any warnings.
    8. Convert the new `.xml` to `.hkx` with [hkxpackbb](https://discord.com/channels/529802828278005773/529900741998149643/699509305929629849).

## Put it in the game

1. Go to the folder you unpacked from the `.dcx` in the [Flver step](flver.md#before-you-start).
2. Replace the `.hkx` in it with your new one. If you saved the `.flver` outside of this folder for any reason, replace it too. Give them the same names as the original files. If you want to use your own names, change them in `_witchy-bnd4.xml` too.
3. Drop the folder on `WitchyBND.exe`. It packs the folder back into a `.dcx`.

From here you should know how to install the mod. Test it in the game and see if there are any issues left.

Something doesn't work? See [Troubleshooting](troubleshooting.md).
