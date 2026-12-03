# What a vertical slice is

A **vertical slice** is one feature, top to bottom, kept in one place: the request that starts it (a command, or a question for a view), the rule that decides, the events it records or reads, and the endpoint or screen it answers. Code is grouped by feature, not spread across layers of controllers, services and repositories. On an Event Modeling board each slice (a command, a view or an automation) becomes one slice of code, so the model and the code line up one to one.

The plants in the Vertical slices bed are **tools that help you build slices**: mediators and handlers (MediatR, Wolverine, Immediate.Handlers), endpoint libraries (FastEndpoints), whole frameworks that do slices and event sourcing together. None of them is required. Plain web endpoints with a small, pure "decide" function per slice are vertical slices too. If that's how you work, type it in as your own when you build your EVE stack.

Here is one small slice in C#, with no library. A gardener plants a seed in a bed; planting the same seed twice changes nothing. The rule is a plain function you can test without a web server or a database, and the endpoint only loads the bed's events, asks the rule, and saves what it returns.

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

A view slice is the same idea the other way round: a function from events to exactly what one screen shows.

```csharp
// Features/Garden/SeedsInBed.cs
public static class SeedsInBed
{
    public static string[] Project(IEnumerable<object> history, string bed) =>
        history.OfType<SeedPlanted>().Where(e => e.Bed == bed).Select(e => e.Name).ToArray();
}
```

And the test reads like the board: given these events, when this command, then these events.

```csharp
var given = new object[] { new SeedPlanted("slices", "Wolverine") };
var then  = PlantSeedSlice.Decide(given, new PlantSeed("slices", "Wolverine"));
Assert.Empty(then);   // planting it again records nothing
```

`IEventStore` stands for whichever event store you use. With a library such as Wolverine or MediatR, `Decide` becomes the handler and the library routes the command to it; the shape of the slice stays the same.
