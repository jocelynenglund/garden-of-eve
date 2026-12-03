# What event sourcing is

**Event sourcing** means storing what happened instead of only what is true now. Each change is saved as an event, appended to a list that is never edited, and the current state is worked out by reading the events in order. A bank account works this way: the balance is not the record, the transactions are.

## Events, streams and state

- An **event** is a fact in the past tense with the data that matters: *Seed planted, bed: slices, name: Wolverine*.
- Events are kept in **streams**, usually one per thing that changes together: *bed-slices* holds everything that happened to that bed.
- **State** is a fold over a stream: start from nothing and apply each event in turn. Any question about the past can be answered by folding up to that point.
- **Projections** (the views from Event Modeling) turn events into the shape a screen needs, and can be rebuilt from the events at any time.

## In JavaScript

The same garden as on the Vertical slices tab. The store only appends and reads; the state is a plain function over the events.

```js
// The events of one bed, oldest first: this is what is stored
const history = [
  { type: 'SeedPlanted', bed: 'slices', name: 'Wolverine' },
  { type: 'SeedPlanted', bed: 'slices', name: 'MediatR' },
  { type: 'PlantPulled', bed: 'slices', name: 'MediatR' },
];

// State is a fold: start empty, apply each event in turn
const growing = history.reduce((names, e) =>
  e.type === 'SeedPlanted' ? [...names, e.name]
  : e.type === 'PlantPulled' ? names.filter(n => n !== e.name)
  : names, []);

// growing is ['Wolverine']; the history still says MediatR was there once
```

## In C#

```csharp
public record SeedPlanted(string Bed, string Name);
public record PlantPulled(string Bed, string Name);

public static class Growing
{
    // State is a fold over the bed's events
    public static IReadOnlyList<string> Of(IEnumerable<object> history) =>
        history.Aggregate(ImmutableList<string>.Empty, (names, e) => e switch
        {
            SeedPlanted p => names.Add(p.Name),
            PlantPulled p => names.Remove(p.Name),
            _ => names,
        });
}
```

## Appending safely

Two people can plant at the same moment. An event store protects a stream with its **version**: you read the stream, decide, and append only if no one else appended since (otherwise you read again and decide again). **Dynamic consistency boundaries** (DCB, the red fruit in the garden) go further: instead of one fixed stream, the store checks that no new event matching your question arrived, for example *no seed named Wolverine in any bed*.

## Why it helps

You keep the whole story: audits, debugging and "what did this look like last Tuesday" come for free, new views can be built from old events, and the events are exactly the orange notes on the Event Modeling board, so the model and the stored data speak the same language. The cost is a different way of thinking about data, and care when an event's shape has to change. The tools in the Event sourcing bed are event stores and the libraries that read and write them.

## Sources and further reading

- [Event Sourcing FAQ](https://eventmodelers.ai/docs/eventsourcing-faq/) (eventmodelers.ai docs)
- [The day event sourcing finally made sense](https://eventmodelers.ai/docs/blog/event-sourcing-simple/) (eventmodelers.ai docs)
- [How does DCB affect Event Modeling?](https://eventmodelers.ai/docs/blog/dcb-dynamic-consistency-boundary-event-modeling/) (eventmodelers.ai docs)
- [Event Modeling: What is it?](https://eventmodeling.org/posts/what-is-event-modeling/), on how the events on the board are the ones you store (eventmodeling.org)
- Martin Dilger, [Understanding Eventsourcing](https://leanpub.com/eventmodeling-and-eventsourcing), a book on Event Modeling, event sourcing and slices together (Leanpub)
