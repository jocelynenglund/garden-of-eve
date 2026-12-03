# What a vertical slice is

A **vertical slice** is one feature, top to bottom, kept in one place: the request that starts it (a command, or a question for a view), the rule that decides, the events it records or reads, and the endpoint or screen it answers. Code is grouped by feature, not spread across layers of controllers, services and repositories. On an Event Modeling board each slice (a command, a view or an automation) becomes one slice of code, so the model and the code line up one to one.

The plants in the Vertical slices bed are **tools that help you build slices**: mediators and handlers (MediatR, Wolverine, Immediate.Handlers), endpoint libraries (FastEndpoints), whole frameworks that do slices and event sourcing together. None of them is required. Plain functions per slice are vertical slices too. If that's how you work, type it in as your own when you build your EVE stack.

## The slice in JavaScript

Here is one small slice in plain JavaScript, with no library and no server: the events live in the browser. A gardener plants a seed in a bed; planting the same seed twice changes nothing. The rule is a plain function you can test on its own, and the form only reads the events, asks the rule, and saves what it returns.

```js
// slices/plant-seed.js: the whole slice in one file

// The rule: given what has happened, what happens now?
export function decide(history, { bed, name }) {
  const planted = history.some(e => e.type === 'SeedPlanted' && e.bed === bed && e.name === name);
  return planted ? [] : [{ type: 'SeedPlanted', bed, name }];
}

// The control: the form reads the events, decides, appends.
export function wire(form, store) {
  form.addEventListener('submit', e => {
    e.preventDefault();
    store.append(decide(store.read(), { bed: form.bed.value, name: form.name.value }));
  });
}
```

A view slice is the same idea the other way round: a function from events to exactly what one screen shows.

```js
// slices/seeds-in-bed.js
export const seedsInBed = (history, bed) =>
  history.filter(e => e.type === 'SeedPlanted' && e.bed === bed).map(e => e.name);
```

The store is the only part that knows where events are kept. Here it is the browser's `localStorage`, to keep the sample short; a real app would use IndexedDB (more room), or an event store on a server.

```js
// store.js: an append-only list of events, kept in this browser
export const store = {
  read: () => JSON.parse(localStorage.getItem('garden') ?? '[]'),
  append: events => localStorage.setItem('garden', JSON.stringify([...store.read(), ...events])),
};
```

And the test reads like the board: given these events, when this command, then these events. It runs with `node --test`, no browser needed.

```js
import test from 'node:test';
import assert from 'node:assert/strict';
import { decide } from './slices/plant-seed.js';

test('planting the same seed again records nothing', () => {
  const given = [{ type: 'SeedPlanted', bed: 'slices', name: 'Wolverine' }];
  assert.deepEqual(decide(given, { bed: 'slices', name: 'Wolverine' }), []);
});
```

## The same slice in C#

On a server the slice keeps its shape. Here it is in C# with plain Minimal APIs, still with no library: the rule is the same function, and the endpoint loads the bed's events, decides and appends.

```csharp
// Features/Garden/PlantSeed.cs: the whole slice in one file
public record PlantSeed(string Bed, string Name);    // the command
public record SeedPlanted(string Bed, string Name);  // the event it records

public static class PlantSeedSlice
{
    // The rule: given what has happened, what happens now?
    public static object[] Decide(IReadOnlyList<object> history, PlantSeed cmd) =>
        history.OfType<SeedPlanted>().Any(e => e.Name == cmd.Name)
            ? []                                  // already planted: nothing new
            : [new SeedPlanted(cmd.Bed, cmd.Name)];

    // The endpoint: load the bed's events, decide, append.
    public static void Map(WebApplication app) =>
        app.MapPost("/beds/{bed}/seeds", async (string bed, PlantSeed cmd, IEventStore store) =>
        {
            var history = await store.Read($"bed-{bed}");
            await store.Append($"bed-{bed}", Decide(history, cmd with { Bed = bed }));
            return Results.Ok();
        });
}
```

The view slice:

```csharp
// Features/Garden/SeedsInBed.cs
public static class SeedsInBed
{
    public static string[] Project(IEnumerable<object> history, string bed) =>
        history.OfType<SeedPlanted>().Where(e => e.Bed == bed).Select(e => e.Name).ToArray();
}
```

And the test:

```csharp
var given = new object[] { new SeedPlanted("slices", "Wolverine") };
var then  = PlantSeedSlice.Decide(given, new PlantSeed("slices", "Wolverine"));
Assert.Empty(then);   // planting it again records nothing
```

`IEventStore` stands for whichever event store you use. With a library such as Wolverine or MediatR, `Decide` becomes the handler and the library routes the command to it; the shape of the slice stays the same.

## Sources and further reading

- [Reliably planning software with slices](https://eventmodelers.ai/docs/blog/planning-software-slices/) (eventmodelers.ai docs)
- [How simple should a command handler be?](https://eventmodelers.ai/docs/blog/command-handler-simplicity/) (eventmodelers.ai docs)
- Adam Dymitruk, [Event Modeling: What is it?](https://eventmodeling.org/posts/what-is-event-modeling/), where each step on the board becomes a slice (eventmodeling.org)
- Martin Dilger, [Understanding Eventsourcing](https://leanpub.com/eventmodeling-and-eventsourcing), a book on Event Modeling, event sourcing and slices together (Leanpub)
