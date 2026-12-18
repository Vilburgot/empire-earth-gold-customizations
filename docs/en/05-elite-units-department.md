# Elite Units Department

**English** | [Português (Brasil)](../05-elite-units-department.md)

## Final behavior

Implemented in **Art of Conquest**. The civilization must select the bonus in **Available Bonuses**. Its building is available from the Middle Ages through the Space Age and produces special units for resources, subject to their epoch requirements.

The initial factory appearance was replaced by the **Tower of London**, a special scenario object normally unavailable for construction. The new object retains its own identity, production and unlock conditions.

| Element | Final value |
|---|---|
| Reserved bonus attribute | 36 |
| Interface cost | 50 points; normalized value `0.5` |
| New object | 753 |
| Construction technology | 6901 |
| Unlock technology | 1929 |
| Activation event | 1499 |
| Effect indices | 1899–1999 inclusive |
| Building string | 60000 |
| Bonus string | 32841 |
| Bonus label | `Elite Units Department (Epochs: 6-15)` |
| First internal epoch | 5, interface epoch 6 |
| Base health | 3000 |
| Cost | 450 wood + 300 stone + 250 gold |
| Base time | 75 s |
| Button | 1549, position 39 |
| Model | Tower of London, original object 516, graphic 661 |
| Icon | `textures/but_toweroflondon.sst` |

Citizens, objects 32 and 480, received the construction technology. The appearance change copied the relevant graphic, scale, footprint, selection circle, shadow and spatial fields while preserving the rest of the new object. The original Tower of London was not turned into a global producer.

## Catalog of 100 special units

One hundred production nodes were cloned without replacing their originals:

| Producer | New entries |
|---|---:|
| Elite Units Department | 76 |
| Airport | 16 |
| Dock | 6 |
| Space Dock | 2 |

The [complete catalog](../../catalogs/unidades-especiais.en.md) lists IDs, internal names, epochs, technologies, producers and costs. Air, naval and space units retain suitable producers; ships, for example, use the Dock rather than the land building.

Selection targeted scenario- or power-related objects with health, movement, ownership and a suitable unit type. Static objects, flags, cameras, artifacts and buildings were excluded. A reusable native button was also required. These are 100 selected entries; other hidden objects may be absent.

Each clone requires technology 1929 and loses its scenario-only restriction. Its first epoch is at least the Middle Ages, respecting the producer's practical limits. Existing nonzero costs were retained; otherwise, base values from the historical script were applied. Cloned production times were clamped to 30–120 s.

## Reserved attribute instead of power 61

The civilization structure has 60 slots. Adding power ID 61 to the database does not make it fit that fixed structure. The final implementation uses reserved attribute **36**, verified unused in the inspected original civilizations, and routes it to the new power-vector entry.

`dbcivpowers.dat` grew from 23 to 24 records. Original powers 38–60 were preserved. Access, copy and application helpers map attribute 36 to the new entry without incorrectly enlarging the fixed structure.

## Activation event

Technology 1929 initially lacked an event enabling the building. The fix reused empty reserved positions: event 1499 and 101 effects. Based on the original Market event, they enable construction technology 6901 and the 100 cloned production nodes.

This preserves reserved event/effect bank counts. The selected bonus grants the event, retaining the civilization requirement.

## Placeholder text and leading space

Attribute 36 was formatted as a percentage using `Placeholder9`. Two different routines built the labels; both the general and list formatters needed correction.

An empty serialized field disrupted subsequent menu options. A space restored parsing but indented the name. The final fix restores native serialization and uses the special-power display path to clean the prefix **after parsing the row**. The saved identifier is not simply changed to 61 for display.

Vilburgot confirmed the building in game and later the name without the extra space. The next chapter explains the single-headquarters rule.
