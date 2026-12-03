# What Event Modeling is

**Event Modeling** is a way to design a system by drawing what happens in it, in order, on one long timeline that everyone can read: people from the business, designers and developers alike. Adam Dymitruk described it in 2018; the method and its notation are on [eventmodeling.org](https://eventmodeling.org).

## What goes on the board

Reading left to right, the board tells the story of the system one step at a time, with four kinds of notes:

- **Screens** (or other triggers) along the top: what a person sees and does.
- **Commands** (blue): what someone asks the system to do, like *Plant seed*.
- **Events** (orange): facts the system records, in the past tense, like *Seed planted*. They are the heart of the model.
- **Views** (green), also called read models: what a screen or a process reads, like *Seeds in this bed*.

Events sit in swimlanes, one for each part of the system that owns them. An **automation** (a gear) is a process that reads a view and sends a command on its own, with no person involved.

## Four patterns, one slice each

Every step on the board is one of four small patterns, and each becomes one **slice** of the work:

- **Command:** screen → command → event. *The gardener plants a seed: Plant seed → Seed planted.*
- **View:** events → view → screen. *Seed planted → Seeds in this bed → the bed's screen.*
- **Automation:** view → process → command. *Every morning, a process reads Beds needing water and sends Water bed.*
- **Translation:** an outside system's event becomes one of yours. *The weather service says rain → Rain recorded.*

Here is the seed example as a strip of board, in text:

```text
 Screen     [ Bed: Plant a seed ]                    [ Bed: what grows here ]
                  |                                             ^
 Command    ( Plant seed )                                      |
                  |                                             |
 Event      < Seed planted >  ------------------>  [[ Seeds in this bed ]]   View
```

## Given, when, then

Each slice gets examples written as **Given / When / Then**: given these events, when this command, then these events (or a refusal). For a view: given these events, then the view shows this. *Given Wolverine was planted in the slices bed, when the gardener plants Wolverine there again, then nothing new is recorded.* The examples are the agreement between the business and the code, and they become the tests.

## Why it helps

The model is a blueprint the whole team can check before code is written: every field on a screen has to come from an event, and every event has to come from a command or a translation. Because the work is already cut into slices, each slice can be built, tested and estimated on its own, which is where the other two beds come in. The tools in the Event modeling bed are boards and editors for drawing this, some with code generation.

## Sources and further reading

- Adam Dymitruk, [Event Modeling: What is it?](https://eventmodeling.org/posts/what-is-event-modeling/), the original description (eventmodeling.org)
- [Event Modeling cheat sheet](https://eventmodeling.org/posts/event-modeling-cheatsheet/) (eventmodeling.org)
- [Event Modeling FAQ](https://eventmodelers.ai/docs/eventmodeling-faq/) (eventmodelers.ai docs)
- [Describing business rules with Given/When/Then](https://eventmodelers.ai/docs/blog/eventmodeling-with-given-when-then/) (eventmodelers.ai docs)
- Martin Dilger, [Understanding Eventsourcing](https://leanpub.com/eventmodeling-and-eventsourcing), a book on Event Modeling, event sourcing and slices together (Leanpub)
