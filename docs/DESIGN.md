# Design: BLExplain

`blexplain` is a small Python package that explains what a Bluetooth Low Energy (BLE) device is broadcasting, in plain English. It's for people who are learning BLE. The module's description and setup instructions are available in the [README](../README.md).

What the package needs to do:

> - Take the raw bytes of a BLE advertising payload and return an explanation a person can read.
> - Explain flags and device names.
> - Show any other field type as unknown, with its raw bytes, and keep reading the fields after it.
> - Never crash on a payload that is empty, cut off, or contains invalid text, because the bytes come from strangers' devices.
> - Say so when a payload was cut off, instead of passing it off as complete.
> - Work without installing any other packages.

## 2. What each class owns

**`blexplain`** (a module, not a class)

- **Owns:** two constants, `FLAGS_TYPE` and `NAME_TYPE`. It keeps no payloads or results between calls, so the same payload always gives the same explanation.
- **Can do:** explain a BLE advertising payload in plain English, one line per field, with a note at the end if the payload was cut off
- **Non-public:**
  - `split_fields(payload)`: it leaves out a field that was cut off, without saying so. Only `explain()` adds the "Cut off" note, so code that called `split_fields()` directly could mistake a broken payload for a complete one. It hands back a new list each time, so changing that list can't affect a later call.
  - `explain_field(field_type, data)`: it trusts that the type and data came from the same field. If any code could pair them up itself, a name could be explained as flags.
  - `explain_flags(data)` and `explain_name(data)`: neither one checks the type, because `explain_field()` already has. If any code sent flags to `explain_name()`, the byte `06` would come back as an invisible character instead of "discoverable, BLE only".

**`Field`**

- **Owns:** its type number and its data, without the length byte
- **Can do:** nothing; it only holds facts, and they can't be changed after it's created
- **Non-public:** none

## 3. Relationships

- `blexplain -> Field`, one-way. `split_fields()` creates one `Field` for each complete field in the payload. It answers "what fields are in this payload?" by reading the bytes once, from start to end. A `Field` doesn't need a reference back, because it never has to ask where it came from.

## 4. Design strategies

**Coordinator:** `explain()`

- **Collections it owns:** none that last. It builds a list of lines during each call, joins them, and returns the result.
- **Rules it enforces:** every complete field gets exactly one line, in the order it was broadcast; if bytes are left over that aren't padding, the last line says how many were expected and how many arrived; and a payload with nothing to explain returns "Empty payload".

**Type-driven behavior:** `explain_field()`

Nothing here has a status that changes over time. What decides the behavior is the field's type, which is fixed when the device sends it.

- **`1`** (flags): handled by `explain_flags()`
- **`9`** (name): handled by `explain_name()`
- **anything else**: explained as unknown, with its bytes shown as hex

Supporting a new type means writing one function and adding one `if`. Nothing else has to change.

**Intermediary:** none

- No two objects need something in between to connect them. `Field` does keep a type and its data together, because the data can't be understood without the type.

**Input-by-outcome table.** This takes the place of a status-by-method table. It shows what `split_fields()` does at each step through the payload.

- **The whole field is there:** adds a `Field`, then moves to the next one
- **The length is `0`:** stops, because the rest is padding
- **The length runs past the end:** stops, and `explain()` adds the "Cut off" line
- **No bytes are left:** stops, because the payload is finished

**Creator.**

- `split_fields(payload)` creates each `Field`. It is the only function that works with lengths and positions, so it can check that the whole field is there before the `Field` exists. That way, every `Field` is complete.
