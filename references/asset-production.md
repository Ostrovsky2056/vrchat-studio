# Asset production adapters

Use Blender, Maya, another suitable tool, procedural generation, or an existing lawful FBX/GLB. State why the tool matches this deliverable. Save editable source and provenance (tool and version, textures used, any AI involvement where relevant). Never bundle licensed dependencies or source assets without redistribution rights.

- **Outfit / hair:** body proportions, armature, target body shape keys and weights must match the promised version; sculpt is not fit. Split geometry versus textures where it helps thickness, seams, hair silhouette or performance. Export with scale, orientation, bone names, material slots, UVs and blendshape data preserved; verify by reimport.
- **Accessory:** separate mounting object, reusable asset and visual states. Aim for legibility at a normal distance with and without scene Bloom. Use control defaults that behave safely when removed or hidden.
- **World:** separate scene shell, collision, spawn, interactive objects and lighting. A generic scene asset and a VRChat Worlds SDK scene are different products. Record generated versus baked lighting and plugin dependencies.
- **Generic source asset:** only require Unity when declared as a Unity-ready product. Reimport in a compatible viewer, inspect external texture paths and units.
- In Unity, read the target project versions and dependencies; do not assume they're portable. Import into a disposable QA copy. Modular Avatar or batch C# automation may be used if appropriate. Browse [Avatars](https://creators.vrchat.com/avatars/creating-your-first-avatar/) or [Worlds](https://creators.vrchat.com/worlds/creating-your-first-world/) for current SDK requirements.
