---
name: unity-scriptableobjects
description: "Unity 6.3 LTS data and decoupling with ScriptableObjects: CreateAssetMenu config assets, shared runtime variables, event channels and .asset files made from code."
license: Apache-2.0
risk: safe
date_added: 2026-12-13
metadata:
  origin: upstream
  source: sickn33/agentic-awesome-skills
  source_path: skills/unity-scriptableobjects/SKILL.md
  source_commit: b1facf792d8ac7b663a0a70d8590b505e6d9d1f1
  source_url: "https://github.com/sickn33/agentic-awesome-skills/tree/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/unity-scriptableobjects"
  upstream_name: unity-scriptableobjects
  upstream_license: Apache-2.0
  attribution: sickn33 / AAS contributors
  tier: bulk
  synced_at: "2026-12-18T21:52:42Z"
---

# Unity ScriptableObject Architecture

## Limitations

Adapted 2026-12-13 from the [upstream guide](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/unity/unity-scriptableobjects/SKILL.md). Resolve relative file paths in [its source directory](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/38c4a0267b7fc7e454a53186992ba30d209f04ac/skills/unity/unity-scriptableobjects). Match the project’s engine version. Test the smallest playable case before integrating.

Use `ScriptableObject` assets in Unity 6.3 LTS (6000.3) for shared data and for decoupling
systems: configuration, event channels and registries that live as project assets instead of
scene singletons. An SO asset is a YAML file you can read and check without the Editor.

## When to use

- Designer-editable config (weapon stats, level data), one value shared by unrelated
  systems, senders and listeners that should not reference each other, a live registry of
  active objects without scene scans.
- The project has `*.asset` files backed by `: ScriptableObject` classes.

**When not to use:** state that differs per GameObject belongs on a MonoBehaviour, since an SO
asset is shared by everyone who references it; saving progress → `save-systems`; plain data
that never needs to be an asset can be a `[System.Serializable]` class.

## Workflow

1. **Define the class** deriving from `ScriptableObject`, in a file with the same name, with
   `[CreateAssetMenu]` so designers can create instances.
2. **Create the assets.** Designers use the Assets > Create menu. From code, use an editor
   script (pattern 3) so Unity writes the `.asset` and its `.meta` with a valid GUID. Do not
   hand-write a new `.asset` file: the `m_Script` GUID must match the script's `.meta`.
3. **Reference, do not copy.** MonoBehaviours hold a `[SerializeField]` reference; every
   consumer sees the same data.
4. **Keep mutable runtime state out of serialized fields** (`[System.NonSerialized]`) and
   reset it when Play mode starts (pattern 2), because Play-mode edits to an asset persist in
   the Editor.
5. **Make sure builds include the asset.** Only assets referenced from a scene in the build,
   from another included asset, from a `Resources` folder or from Addressables ship in the
   player.
6. **Verify** with the checks below.

## Patterns

### 1. Config asset

```csharp
using UnityEngine;

[CreateAssetMenu(fileName = "WeaponData", menuName = "Game/Weapon Data")]
public class WeaponData : ScriptableObject
{
    public string displayName = "Pistol";
    public int damage = 10;
    public float fireRate = 0.25f;
    public GameObject projectilePrefab;
}
```

### 2. Shared runtime variable that resets on Play

```csharp
using UnityEngine;

[CreateAssetMenu(menuName = "Game/Float Variable")]
public class FloatVariable : ScriptableObject
{
    [SerializeField] private float initialValue;
    [System.NonSerialized] public float runtimeValue;   // never saved to the asset

    private void OnEnable()
    {
        runtimeValue = initialValue;
#if UNITY_EDITOR
        // With Reload Domain off, OnEnable does not run again on Play, so also reset there.
        UnityEditor.EditorApplication.playModeStateChanged -= ResetOnPlay;
        UnityEditor.EditorApplication.playModeStateChanged += ResetOnPlay;
#endif
    }

#if UNITY_EDITOR
    private void OnDisable() => UnityEditor.EditorApplication.playModeStateChanged -= ResetOnPlay;

    private void ResetOnPlay(UnityEditor.PlayModeStateChange change)
    {
        if (change == UnityEditor.PlayModeStateChange.ExitingEditMode) runtimeValue = initialValue;
    }
#endif
}
```

## Continue the workflow

Continue with the [local guide](https://github.com/sickn33/agentic-awesome-skills/blob/b1facf792d8ac7b663a0a70d8590b505e6d9d1f1/skills/unity-scriptableobjects/references/guide.md) before carrying out the remaining steps.

Verify · Gotchas · References
